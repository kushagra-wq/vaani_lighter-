'use client';
import Link from 'next/link';
import { Container } from './Container';
import { useInView } from '../hooks/useInView';

export function EuphoniaSection() {
  const [sectionRef, sectionInView] = useInView();

  return (
    <section className="py-24 sm:py-32 overflow-hidden" style={{ background: 'transparent' }}>
      <Container>
        <div
          ref={sectionRef}
          style={{
            opacity: sectionInView ? 1 : 0,
            transform: sectionInView ? 'translateY(0)' : 'translateY(24px)',
            transition: 'opacity 0.7s ease, transform 0.7s ease',
          }}
          className="grid grid-cols-1 lg:grid-cols-2 gap-16 lg:gap-24 items-center"
        >
          {/* Left Column: Text Content */}
          <div>
            <span className="inline-flex items-center gap-2 font-mono text-sm tracking-widest uppercase text-[#4285F4] mb-4">
              Speech Accessibility
            </span>
            <h2 className="font-display text-4xl sm:text-5xl lg:text-6xl font-bold text-[#0F172A] tracking-tight leading-tight mb-6">
              Beyond Language:<br />
              <span className="text-[#334155]">Speech Diversity</span>
            </h2>
            <p className="text-xl font-semibold text-[#0F172A] leading-snug mb-6">
              Extending Vaani's work to include speech that differs from typical patterns.
            </p>
            <p className="text-[#64748B] text-lg leading-relaxed mb-10">
              Introducing the Vaani Atypical Speech Corpus — a research dataset focused on speech from individuals with diverse speech patterns, including those shaped by neurological, developmental, and cognitive conditions. This effort builds on Vaani's nationwide data collection capabilities and collaborations with global initiatives such as Project Euphonia, with the aim of enabling more inclusive and robust speech technologies.
            </p>
            <Link
              href="https://sites.research.google/euphonia/about/"
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-2 px-8 py-3.5 bg-[#4285F4] hover:bg-[#1967D2] text-white font-semibold rounded-xl transition-all shadow-lg shadow-[#4285F4]/20"
            >
              Learn More
              <svg className="w-4 h-4" fill="none" stroke="currentColor" strokeWidth={2.5} viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" d="M14 5l7 7m0 0l-7 7m7-7H3" />
              </svg>
            </Link>
          </div>

          {/* Right Column: Card */}
          <div className="relative">
            {/* Decorative background glow */}
            <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-full h-full max-w-[400px] max-h-[400px] bg-[#4285F4] rounded-full blur-[100px] opacity-5 pointer-events-none" />
            
            <div className="relative glass bg-[#FFFFFF] border border-[rgba(15,23,42,0.1)] rounded-[2rem] p-10 sm:p-14 shadow-2xl shadow-[rgba(15,23,42,0.05)] flex flex-col items-center justify-center text-center">
              <span className="text-[10px] sm:text-xs font-bold uppercase tracking-[0.2em] text-[#64748B] mb-8">
                In Collaboration With
              </span>

              {/* Logo Box */}
              <div className="bg-[#F8FAFC] border border-[rgba(15,23,42,0.08)] rounded-2xl py-4 px-8 mb-8 shadow-sm flex items-center justify-center">
                <div className="flex items-center gap-2 text-xl font-bold tracking-tight">
                  <span className="flex text-lg">
                    <span className="text-[#4285F4]">G</span>
                    <span className="text-[#EA4335]">o</span>
                    <span className="text-[#FBBC04]">o</span>
                    <span className="text-[#4285F4]">g</span>
                    <span className="text-[#34A853]">l</span>
                    <span className="text-[#EA4335]">e</span>
                  </span>
                  <span className="text-[#334155] ml-1 font-display">Project Euphonia</span>
                </div>
              </div>

              <p className="text-[#334155] text-sm sm:text-base leading-relaxed mb-10 max-w-sm">
                Project Euphonia is a Google Research initiative working to improve speech recognition for people with non-standard speech.
              </p>

              <Link
                href="https://sites.research.google/euphonia/about/"
                target="_blank"
                rel="noopener noreferrer"
                className="text-[#4285F4] font-semibold hover:text-[#1967D2] transition-colors flex items-center gap-1 group"
              >
                Learn about Project Euphonia 
                <svg className="w-4 h-4 group-hover:translate-x-1 transition-transform" fill="none" stroke="currentColor" strokeWidth={2.5} viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" d="M9 5l7 7-7 7" />
                </svg>
              </Link>
            </div>
          </div>
        </div>
      </Container>
    </section>
  );
}
