import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { User, Lock, Eye, EyeOff, LogIn, ShieldCheck } from 'lucide-react';
import { GoogleLogin } from '@react-oauth/google';
import { useAuth } from '../context/AuthContext';
import AuthLayout from '../components/ui/AuthLayout';

export default function Login() {
  const navigate = useNavigate();
  const { login, loginWithGoogle } = useAuth();

  const [showPassword, setShowPassword] = useState(false);
  const [rememberMe, setRememberMe] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const [formData, setFormData] = useState({ email: '', password: '' });

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
    setError('');
  };

  const handlePasswordLogin = async (e) => {
    e.preventDefault();
    if (!formData.email || !formData.password) {
      setError('Please enter both email and password');
      return;
    }
    setLoading(true);
    setError('');
    const result = await login(formData.email, formData.password);
    if (result.success) {
      navigate('/dashboard');
    } else {
      setError(result.error);
    }
    setLoading(false);
  };

  const handleGoogleLogin = async (response) => {
    setLoading(true);
    setError('');
    const result = await loginWithGoogle(response.credential);
    if (result.success) {
      navigate('/dashboard');
    } else {
      setError(result.error || 'Google sign-in failed. Please try again.');
    }
    setLoading(false);
  };

  return (
    <AuthLayout>
      <div className="w-full max-w-[420px] flex flex-col gap-8">
        {/* Heading */}
        <div className="flex flex-col gap-2">
          <h2 className="text-3xl font-bold leading-tight tracking-tight">Welcome Back</h2>
          <p className="text-gray-500 dark:text-muted text-sm font-normal">
            Please sign in to access your secure dashboard.
          </p>
        </div>

        {/* Login Form */}
        <form className="flex flex-col gap-5" onSubmit={handlePasswordLogin}>
          {error && (
            <div className="p-3 bg-red-50 dark:bg-red-900/20 border border-red-200 dark:border-red-800 rounded-lg text-sm text-red-600 dark:text-red-400">
              {error}
            </div>
          )}

          {/* Email */}
          <div className="flex flex-col gap-2">
            <label className="text-sm font-medium" htmlFor="email">Email</label>
            <div className="relative flex items-center">
              <User className="absolute left-4 w-5 h-5 text-gray-400 dark:text-muted" />
              <input
                id="email"
                name="email"
                type="email"
                placeholder="Enter your email address"
                value={formData.email}
                onChange={handleInputChange}
                className="flex w-full h-12 rounded-lg border border-gray-300 dark:border-surface-border bg-white dark:bg-surface-dark px-11 py-3 text-base placeholder:text-gray-400 dark:placeholder:text-muted focus:border-primary focus:ring-1 focus:ring-primary focus:outline-none transition-all"
              />
            </div>
          </div>

          {/* Password */}
          <div className="flex flex-col gap-2">
            <label className="text-sm font-medium" htmlFor="password">Password</label>
            <div className="relative flex items-center">
              <Lock className="absolute left-4 w-5 h-5 text-gray-400 dark:text-muted" />
              <input
                id="password"
                name="password"
                type={showPassword ? 'text' : 'password'}
                placeholder="Enter your password"
                value={formData.password}
                onChange={handleInputChange}
                className="flex w-full h-12 rounded-lg border border-gray-300 dark:border-surface-border bg-white dark:bg-surface-dark px-11 py-3 text-base placeholder:text-gray-400 dark:placeholder:text-muted focus:border-primary focus:ring-1 focus:ring-primary focus:outline-none transition-all"
              />
              <button
                type="button"
                onClick={() => setShowPassword(!showPassword)}
                className="absolute right-4 text-gray-400 dark:text-muted hover:text-gray-600 dark:hover:text-white focus:outline-none"
              >
                {showPassword ? <EyeOff className="w-5 h-5" /> : <Eye className="w-5 h-5" />}
              </button>
            </div>
          </div>

          {/* Remember & Forgot */}
          <div className="flex items-center justify-between">
            <label className="flex items-center gap-2 cursor-pointer">
              <input
                type="checkbox"
                checked={rememberMe}
                onChange={(e) => setRememberMe(e.target.checked)}
                className="w-4 h-4 rounded border-gray-300 text-primary focus:ring-primary dark:border-surface-border dark:bg-surface-dark"
              />
              <span className="text-sm text-gray-500 dark:text-muted">Remember me</span>
            </label>
            <Link to="/forgot-password" className="text-sm font-semibold text-primary hover:text-blue-400 hover:underline">
              Forgot Password?
            </Link>
          </div>

          {/* Submit */}
          <button
            type="submit"
            disabled={loading}
            className="mt-2 flex h-12 w-full items-center justify-center gap-2 rounded-lg bg-primary px-6 text-white font-bold tracking-wide hover:bg-blue-600 focus:ring-4 focus:ring-blue-500/30 transition-all shadow-lg shadow-blue-500/20 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {loading ? (
              <>
                <div className="animate-spin rounded-full h-5 w-5 border-t-2 border-b-2 border-white" />
                Signing In...
              </>
            ) : (
              <>
                <LogIn className="w-5 h-5" />
                Secure Login
              </>
            )}
          </button>
        </form>

        {/* Footer */}
        <div className="flex flex-col items-center gap-6 mt-4">
          <div className="relative w-full flex items-center justify-center">
            <div className="absolute inset-0 flex items-center">
              <div className="w-full border-t border-gray-200 dark:border-surface-border" />
            </div>
            <span className="relative z-10 bg-background-light dark:bg-background-dark px-4 text-sm text-gray-500 dark:text-muted">
              Or
            </span>
          </div>

          <div className="w-full">
            <GoogleLogin
              onSuccess={handleGoogleLogin}
              onError={() => setError('Google sign-in failed. Please try again or check your browser settings.')}
              theme="filled_blue"
              size="large"
              width="420"
              text="continue_with"
            />
          </div>

          <p className="text-sm text-gray-500 dark:text-muted">
            New to MedAI?
            <Link to="/register" className="font-bold text-primary hover:text-blue-400 hover:underline ml-1">
              Create an account
            </Link>
          </p>

          <div className="flex items-center gap-2 text-xs text-gray-400 dark:text-gray-500 mt-4">
            <ShieldCheck className="w-4 h-4" />
            <span>HIPAA Compliant Platform</span>
            <span className="mx-1">•</span>
            <span>AES-256 Encryption</span>
          </div>
        </div>
      </div>
    </AuthLayout>
  );
}
