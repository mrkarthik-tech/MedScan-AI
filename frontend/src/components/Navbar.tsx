import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { Activity, Layers, History, BarChart3, Info, ShieldCheck, FileText } from 'lucide-react';

export const Navbar: React.FC = () => {
  const location = useLocation();

  const navLinks = [
    { name: 'Analyze X-Ray', path: '/analyze', icon: Activity },
    { name: 'Model Zoo', path: '/models', icon: Layers },
    { name: 'Analytics', path: '/dashboard', icon: BarChart3 },
    { name: 'History', path: '/history', icon: History },
    { name: 'Disclaimer', path: '/disclaimer', icon: ShieldCheck },
    { name: 'About', path: '/about', icon: Info },
  ];

  return (
    <nav className="bg-slate-900/80 backdrop-blur-md border-b border-slate-800 sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          <Link to="/" className="flex items-center gap-3 group">
            <div className="w-9 h-9 rounded-xl bg-gradient-to-tr from-teal-600 to-cyan-500 flex items-center justify-center text-white shadow-lg shadow-teal-500/20 group-hover:scale-105 transition-transform">
              <Activity className="w-5 h-5" />
            </div>
            <div>
              <span className="text-lg font-bold tracking-tight text-white flex items-center gap-1.5">
                MedScan <span className="text-teal-400">AI</span>
                <span className="text-[10px] uppercase tracking-widest px-1.5 py-0.5 rounded bg-teal-950 text-teal-300 border border-teal-800 font-mono">v1.0</span>
              </span>
              <p className="text-[10px] text-slate-400 tracking-tight hidden sm:block">Whole-Body Medical Radiography AI</p>
            </div>
          </Link>

          <div className="hidden md:flex items-center gap-1">
            {navLinks.map((link) => {
              const Icon = link.icon;
              const isActive = location.pathname === link.path;
              return (
                <Link
                  key={link.path}
                  to={link.path}
                  className={`flex items-center gap-2 px-3.5 py-2 rounded-lg text-xs sm:text-sm font-medium transition-all ${
                    isActive
                      ? 'bg-teal-500/10 text-teal-300 border border-teal-500/30'
                      : 'text-slate-300 hover:text-white hover:bg-slate-800/60'
                  }`}
                >
                  <Icon className={`w-4 h-4 ${isActive ? 'text-teal-400' : 'text-slate-400'}`} />
                  {link.name}
                </Link>
              );
            })}
          </div>

          <div className="flex items-center gap-3">
            <Link
              to="/analyze"
              className="bg-gradient-to-r from-teal-500 to-cyan-600 hover:from-teal-400 hover:to-cyan-500 text-white text-xs sm:text-sm font-semibold px-4 py-2 rounded-lg shadow-md shadow-teal-500/20 hover:shadow-teal-500/30 transition-all flex items-center gap-1.5"
            >
              <Activity className="w-4 h-4" />
              <span>New Scan</span>
            </Link>
          </div>
        </div>
      </div>
    </nav>
  );
};
