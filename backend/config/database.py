from typing import Any, Optional

from motor.motor_asyncio import AsyncIOMotorClient
from pymongo.server_api import ServerApi
import os

# MongoDB client instance
mongodb_client: Optional[Any] = None
database: Optional[Any] = None


def _build_direct_uri(srv_uri: str) -> Optional[str]:
    """
    Convert mongodb+srv:// URI to a direct mongodb:// URI.
    Uses DNS-over-HTTPS (Google/Cloudflare) to bypass port-53 blocks.
    """
    if not srv_uri.startswith("mongodb+srv://"):
        return None
    try:
        import urllib.request, json

        after_at = srv_uri.split("@", 1)[1]
        hostname = after_at.split("/")[0].split("?")[0]
        srv_name = f"_mongodb._tcp.{hostname}"

        # Try DNS-over-HTTPS — works even when port 53 is blocked
        for doh_url in [
            f"https://dns.google/resolve?name={srv_name}&type=SRV",
            f"https://cloudflare-dns.com/dns-query?name={srv_name}&type=SRV",
        ]:
            try:
                req = urllib.request.Request(
                    doh_url,
                    headers={"Accept": "application/dns-json"},
                )
                with urllib.request.urlopen(req, timeout=5) as resp:
                    data = json.loads(resp.read())
                answers = data.get("Answer", [])
                if not answers:
                    continue
                hosts = []
                for a in answers:
                    parts = str(a["data"]).split()
                    if len(parts) >= 4:
                        port = parts[2]
                        target = parts[3].rstrip(".")
                        hosts.append(f"{target}:{port}")
                if hosts:
                    creds_part = srv_uri.split("@")[0].replace("mongodb+srv://", "")
                    db_part = after_at.split("/", 1)[1] if "/" in after_at else "medai"
                    # Strip any existing query params from db_part
                    db_name_only = db_part.split("?")[0]
                    return (
                        f"mongodb://{creds_part}@{','.join(hosts)}/{db_name_only}"
                        f"?authSource=admin&tls=true&tlsAllowInvalidCertificates=false"
                    )
            except Exception:
                continue
        return None
    except Exception:
        return None


async def connect_db():
    """Connect to MongoDB — tries Atlas (with fast DNS), falls back to local."""
    global mongodb_client, database

    mongodb_uri = os.getenv("MONGODB_URI", "")
    db_name = os.getenv("DB_NAME", "medai")

    # Try Atlas
    if mongodb_uri:
        # First try to resolve SRV quickly to avoid 20s OS DNS timeout
        direct_uri = _build_direct_uri(mongodb_uri)
        uris_to_try = []
        if direct_uri:
            uris_to_try.append(("Atlas (direct)", direct_uri, False))
        # Also try the original SRV URI with a short Motor timeout
        uris_to_try.append(("Atlas (SRV)", mongodb_uri, True))

        for label, uri, use_srv_api in uris_to_try:
            try:
                kwargs = dict(
                    serverSelectionTimeoutMS=6000,
                    connectTimeoutMS=6000,
                    socketTimeoutMS=10000,
                )
                if use_srv_api:
                    kwargs["server_api"] = ServerApi('1')
                client = AsyncIOMotorClient(uri, **kwargs)
                await client.admin.command('ping')
                mongodb_client = client
                database = mongodb_client[db_name]
                print(f"[OK] MongoDB Connected ({label}): {database.name}")
                return
            except Exception as e:
                print(f"[WARN] {label} failed: {str(e)[:80]}")

        print("[WARN] Atlas unreachable — falling back to local MongoDB...")

    # Fallback to local MongoDB
    try:
        client = AsyncIOMotorClient(
            "mongodb://localhost:27017",
            serverSelectionTimeoutMS=4000,
            connectTimeoutMS=4000,
        )
        await client.admin.command('ping')
        mongodb_client = client
        database = mongodb_client[db_name]
        print(f"[OK] MongoDB Connected (local): {database.name}")
    except Exception as e2:
        print(f"[ERROR] Local MongoDB also failed: {e2}")
        raise RuntimeError(
            "Could not connect to MongoDB. "
            "Check your internet for Atlas, or start local MongoDB."
        )


async def close_db():
    """Close MongoDB connection"""
    global mongodb_client
    if mongodb_client:
        mongodb_client.close()
        print("[OK] MongoDB connection closed")


def get_database() -> Any:
    """Get database instance"""
    if database is None:
        raise RuntimeError("Database is not connected. Call connect_db() before get_database().")
    return database
