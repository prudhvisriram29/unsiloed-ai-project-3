
import React, { useState, useEffect, useRef } from 'react';
import Header from './components/Header';
import Hero from './components/Hero';
import Visualizer from './components/Visualizer';
import TransformDemo from './components/TransformDemo';
import { AppSection } from './types';

const App: React.FC = () => {
  const [activeSection, setActiveSection] = useState<AppSection>(AppSection.HERO);
  const scrollContainerRef = useRef<HTMLDivElement>(null);

  const scrollTo = (section: AppSection) => {
    const element = document.getElementById(section);
    if (element) {
      element.scrollIntoView({ behavior: 'smooth' });
      setActiveSection(section);
    }
  };

  useEffect(() => {
    const handleScroll = () => {
      const sections = Object.values(AppSection);
      for (const section of sections) {
        const element = document.getElementById(section);
        if (element) {
          const rect = element.getBoundingClientRect();
          if (rect.top >= 0 && rect.top <= window.innerHeight / 2) {
            setActiveSection(section);
          }
        }
      }
    };

    window.addEventListener('scroll', handleScroll);
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  return (
    <div className="relative min-h-screen selection:bg-blue-500/30">
      {/* Background Ambience */}
      <div className="fixed inset-0 pointer-events-none z-0">
        <div className="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] bg-blue-900/10 blur-[120px] rounded-full"></div>
        <div className="absolute bottom-[-10%] right-[-10%] w-[50%] h-[50%] bg-indigo-900/10 blur-[120px] rounded-full"></div>
        <div className="absolute inset-0 bg-[url('https://www.transparenttextures.com/patterns/grid-me.png')] opacity-[0.03]"></div>
      </div>

      <Header activeSection={activeSection} onNavClick={scrollTo} />

      <main className="relative z-10 max-w-7xl mx-auto px-6 sm:px-12">
        <section id={AppSection.HERO} className="min-h-screen flex items-center pt-20">
          <Hero onNextClick={() => scrollTo(AppSection.VISUALIZER)} />
        </section>

        <section id={AppSection.VISUALIZER} className="min-h-screen flex flex-col justify-center py-20">
          <Visualizer />
        </section>

        <section id={AppSection.DEMO} className="min-h-screen flex flex-col justify-center py-20">
          <TransformDemo />
        </section>
      </main>

      <footer className="relative z-10 py-12 border-t border-slate-800/50 text-center text-slate-500 text-sm">
        <div className="max-w-7xl mx-auto px-6">
          <p>© 2025 Unsiloed Technologies. All rights reserved.</p>
          <p className="mt-2 font-mono opacity-50 uppercase tracking-widest text-[10px]">Premium Intelligence for Global Enterprise</p>
        </div>
      </footer>
    </div>
  );
};

export default App;
