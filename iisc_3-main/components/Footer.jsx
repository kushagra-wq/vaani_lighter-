"use client";

import Link from "next/link";
import { Container } from "./Container";
import { useInView } from "../hooks/useInView";
import WaveformDivider from './WaveformDivider';

export function Footer() {
  const [topRef, topInView] = useInView();
  const [bottomRef, bottomInView] = useInView();

  return (
    <footer className="relative overflow-hidden" style={{ background: 'transparent' }}>
      {/* Waveform top border */}
      <WaveformDivider color="spectral" height={24} />

      <Container className="relative">
        <div
          ref={topRef}
          style={{
            opacity: topInView ? 1 : 0,
            transform: topInView ? 'translateY(0)' : 'translateY(28px)',
            transition: 'opacity 0.8s ease, transform 0.8s ease',
          }}
          className="pt-16 pb-12 grid grid-cols-1 md:grid-cols-4 gap-12 border-b border-[rgba(15,23,42,0.1)]"
        >
          {/* Column 1: Logo & Description */}
          <div className="md:col-span-1">
            <Link href="/" className="inline-flex items-center gap-2 mb-8">
              <span className="text-2xl font-bold text-[#4285F4]" style={{ fontFamily: "'Noto Sans Devanagari', sans-serif" }}>वाणी</span>
              <span className="text-lg font-bold tracking-wider text-[#0F172A]">VAANI</span>
            </Link>
            <p className="text-sm font-medium text-[#64748B] leading-relaxed max-w-xs mb-10">
              Empowering India through linguistic sovereignty and open speech intelligence.
            </p>
            <div className="flex items-center gap-3">
              <span className="w-2 h-2 rounded-full bg-[#4285F4] animate-pulse shadow-[0_0_8px_rgba(66,133,244,0.6)]"></span>
              <span className="text-xs font-bold tracking-widest text-[#0F172A] uppercase">Open Dataset</span>
            </div>
          </div>

          {/* Column 2: NAVIGATION */}
          <div>
            <h3 className="text-[11px] font-bold text-[#0F172A] uppercase tracking-[0.2em] mb-8">Navigation</h3>
            <ul className="space-y-6">
              {['About', 'Data', 'Team', 'Media'].map((link) => (
                <li key={link}>
                  <Link href={`#${link}`} className="text-[13px] font-bold text-[#64748B] hover:text-[#4285F4] transition-colors uppercase tracking-[0.1em]">
                    {link}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          {/* Column 3: COLLABORATORS */}
          <div>
            <h3 className="text-[11px] font-bold text-[#0F172A] uppercase tracking-[0.2em] mb-8">Collaborators</h3>
            <ul className="space-y-6">
              {['IISc Bangalore', 'ARTPARK', 'Google Cloud'].map((partner) => (
                <li key={partner}>
                  <span className="text-[13px] font-bold text-[#64748B] uppercase tracking-[0.1em]">
                    {partner}
                  </span>
                </li>
              ))}
            </ul>
          </div>

          {/* Column 4: COMMUNITY */}
          <div>
            <h3 className="text-[11px] font-bold text-[#0F172A] uppercase tracking-[0.2em] mb-8">Community</h3>
            <div className="flex flex-col gap-3">
              <a href="https://huggingface.co/datasets/ARTPARK-IISc/VAANI" target="_blank" rel="noopener noreferrer" 
                className="w-full py-3.5 px-4 rounded-xl border border-[rgba(15,23,42,0.1)] text-[#0F172A] font-bold text-[11px] tracking-widest uppercase flex justify-center items-center hover:bg-[#F8FAFC] hover:border-[#4285F4]/30 transition-all bg-white shadow-sm">
                Hugging Face
              </a>
              <div className="flex gap-3">
                <a href="#" className="flex-1 py-3.5 px-4 rounded-xl border border-[rgba(15,23,42,0.1)] text-[#0F172A] font-bold text-[11px] tracking-widest uppercase flex justify-center items-center gap-2 hover:bg-[#F8FAFC] hover:border-[#4285F4]/30 transition-all bg-white shadow-sm">
                  <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 24 24"><path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/></svg>
                  GitHub
                </a>
                <a href="#" className="flex-1 py-3.5 px-4 rounded-xl border border-[rgba(15,23,42,0.1)] text-[#0F172A] font-bold text-[11px] tracking-widest uppercase flex justify-center items-center gap-2 hover:bg-[#F8FAFC] hover:border-[#4285F4]/30 transition-all bg-white shadow-sm">
                  <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 24 24"><path d="M20.317 4.3698a19.7913 19.7913 0 00-4.8851-1.5152.0741.0741 0 00-.0785.0371c-.211.3753-.4447.8648-.6083 1.2495-1.8447-.2762-3.68-.2762-5.4868 0-.1636-.3933-.4058-.8742-.6177-1.2495a.077.077 0 00-.0785-.037 19.7363 19.7363 0 00-4.8852 1.515.0699.0699 0 00-.0321.0277C.5334 9.0458-.319 13.5799.0992 18.0578a.0824.0824 0 00.0312.0561c2.0528 1.5076 4.0413 2.4228 5.9929 3.0294a.0777.0777 0 00.0842-.0276c.4616-.6304.8731-1.2952 1.226-1.9942a.076.076 0 00-.0416-.1057c-.6528-.2476-1.2743-.5495-1.8722-.8923a.077.077 0 01-.0076-.1277c.1258-.0943.2517-.1923.3718-.2914a.0743.0743 0 01.0776-.0105c3.9278 1.7933 8.18 1.7933 12.0614 0a.0739.0739 0 01.0785.0095c.1202.099.246.1981.3728.2924a.077.077 0 01-.0066.1276 12.2986 12.2986 0 01-1.873.8914.0766.0766 0 00-.0407.1067c.3604.698.7719 1.3628 1.225 1.9932a.076.076 0 00.0842.0286c1.961-.6067 3.9495-1.5219 6.0023-3.0294a.077.077 0 00.0313-.0552c.5004-5.177-.8382-9.6739-3.5485-13.6604a.061.061 0 00-.0312-.0286zM8.02 15.3312c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9555-2.4189 2.157-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.9555 2.4189-2.1569 2.4189zm7.9748 0c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9554-2.4189 2.1569-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.946 2.4189-2.1568 2.4189Z"/></svg>
                  Discord
                </a>
              </div>
              <a 
                href="https://docs.google.com/forms/d/e/1FAIpQLSe8K8M4o52P75-rADIklwDzRSsVLT79ATnt-cRbkdroh6H13Q/viewform" 
                target="_blank" 
                rel="noopener noreferrer" 
                className="w-full py-3.5 px-4 rounded-xl bg-[#4285F4] hover:bg-[#1967D2] text-white font-bold text-[11px] tracking-widest uppercase flex justify-center items-center transition-colors shadow-lg shadow-[#4285F4]/20 mt-2"
              >
                Share Feedback
              </a>
            </div>
          </div>
        </div>

        {/* Bottom bar */}
        <div
          ref={bottomRef}
          style={{ opacity: bottomInView ? 1 : 0, transition: 'opacity 0.7s ease 0.2s' }}
          className="py-10 flex flex-col sm:flex-row items-center justify-between gap-6"
        >
          <p className="text-[10px] sm:text-xs text-[#64748B] font-bold tracking-[0.15em] uppercase">
            © 2026 VAANI - SPIRE LAB - IISC & ARTPARK.
          </p>
          <div className="flex items-center gap-6 sm:gap-8">
            <a href="#" className="text-[10px] sm:text-xs font-bold text-[#64748B] hover:text-[#0F172A] transition-colors uppercase tracking-[0.15em]">
              Privacy
            </a>
            <a href="#" className="text-[10px] sm:text-xs font-bold text-[#64748B] hover:text-[#0F172A] transition-colors uppercase tracking-[0.15em]">
              Terms
            </a>
            <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener noreferrer"
              className="text-[10px] sm:text-[11px] font-bold text-[#0F172A] border border-[rgba(15,23,42,0.15)] bg-white px-3 py-1.5 rounded-md uppercase tracking-wider hover:bg-[#F8FAFC] transition-colors">
              CC BY 4.0
            </a>
          </div>
        </div>
      </Container>
    </footer>
  );
}
