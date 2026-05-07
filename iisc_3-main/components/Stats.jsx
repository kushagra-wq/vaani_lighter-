"use client";

import { useState, useEffect, useRef } from 'react'
import { useCounterAnimation, useStatCardsAnimation, useAboutAnimation } from './gsap-provider'
import { useInView } from 'react-intersection-observer'
import WaveformDivider from './WaveformDivider';
import { VoiceWaveHero } from './VoiceWaveHero';
import { Container } from './Container';
import Link from 'next/link';
import { ArrowRightIcon } from '@heroicons/react/outline';

function formatNumber(value, opts = {}) {
  if (value == null || value === "") return "";
  const raw = String(value).trim();
  const match = raw.match(/[\d.,]+/);
  if (!match) return raw;

  const numericPart = match[0].replace(/,/g, "");
  const num = Number(numericPart);
  if (!Number.isFinite(num)) return raw;

  const decimals = (numericPart.split('.')[1] || '').length;
  const formatter = new Intl.NumberFormat("en-IN", {
    maximumFractionDigits: opts.maximumFractionDigits ?? decimals,
    minimumFractionDigits: opts.minimumFractionDigits ?? decimals,
  });

  return formatter.format(num);
}

function formatForDisplay(raw, addPlus = false) {
  if (!raw) return "";
  
  const rawString = String(raw);
  // Extract numeric part and format
  const numericMatch = rawString.match(/[\d.,]+/);
  if (!numericMatch) return raw;
  
  const numericPart = numericMatch[0].replace(/,/g, "");
  const num = Number(numericPart);
  
  if (!Number.isFinite(num)) return raw;
  
  // Format with Indian numbering system
  const formatter = new Intl.NumberFormat("en-IN");
  let formatted = formatter.format(Math.floor(num));
  
  // Preserve 'hrs' suffix if present in original
  if (rawString.includes('hrs') || rawString.includes('hr')) {
    formatted += " hrs";
  }
  
  // Add plus suffix only if explicitly requested (now defaults to false)
  if (addPlus && num >= 1000) {
    formatted += "+";
  }
  
  return formatted;
}

function useCountUp(target, duration = 2500, inView = false, delay = 0) {
  const [count, setCount] = useState("");
  const started = useRef(false);
  const timeoutRef = useRef(null);

  useEffect(() => {
    if (!inView || started.current) return;
    
    // Add delay before starting
    timeoutRef.current = setTimeout(() => {
      started.current = true;
      
      const raw = String(target || "").trim();
      const numericMatch = raw.match(/[\d.,]+/);
      if (!numericMatch) {
        setCount(raw);
        return;
      }

      const numericString = numericMatch[0].replace(/,/g, "");
      const targetValue = parseFloat(numericString);
      if (!Number.isFinite(targetValue)) {
        setCount(raw);
        return;
      }

      const suffix = raw.replace(numericMatch[0], '').trim();
      const hasPlus = raw.includes('+');
      
      const step = targetValue / (duration / 16);
      let current = 0;

      const timer = setInterval(() => {
        current = Math.min(current + step, targetValue);
        const formatted = formatForDisplay(String(current), hasPlus);
        setCount(formatted);
        if (current >= targetValue) {
          clearInterval(timer);
          setCount(formatForDisplay(raw, hasPlus));
        }
      }, 16);

      return () => clearInterval(timer);
    }, delay);

    return () => {
      if (timeoutRef.current) clearTimeout(timeoutRef.current);
    };
  }, [inView, target, duration, delay]);

  return count || formatForDisplay(target);
}


/* ─── Unified Stat Card ─── */
function StatCard({ number, label, inView, delay }) {
  const hasPlus = String(number).includes('+');
  const numberText = String(number).replace('+', '');

  return (
    <div
      className="group rounded-2xl p-6 transition-all duration-300 hover:scale-[1.02]"
      style={{
        background: '#FFFFFF',
        border: '1px solid rgba(15, 23, 42, 0.08)',
        boxShadow: '0 4px 20px rgba(0, 0, 0, 0.05)',
        opacity: inView ? 1 : 0,
        transform: inView ? 'translateY(0)' : 'translateY(20px)',
        transition: `opacity 0.8s ease ${delay}ms, transform 0.8s ease ${delay}ms, transform 0.3s ease`,
        display: 'flex',
        flexDirection: 'column',
        justifyContent: 'center',
        minHeight: '140px'
      }}
    >
      <div className="text-center">
        <div className="flex items-center justify-center gap-1 mb-2">
          <span 
            className="font-sans font-black tracking-tight"
            style={{ 
              fontSize: 'clamp(26px, 2.5vw, 34px)',
              color: '#0F172A',
              lineHeight: 1.1
            }}
          >
            {numberText}
          </span>
          {hasPlus && (
            <span 
              className="font-sans font-black"
              style={{ 
                fontSize: 'clamp(20px, 2vw, 24px)',
                color: 'rgba(15, 23, 42, 0.5)',
                lineHeight: 1.1
              }}
            >
              +
            </span>
          )}
        </div>
        <p 
          className="uppercase tracking-[0.15em] font-bold"
          style={{ 
            fontSize: '11px',
            color: '#64748B',
            marginTop: '8px'
          }}
        >
          {label}
        </p>
      </div>
    </div>
  );
}



export function Stats({ stats }) {
  const [heroRef, heroInView] = useInView();
  const [coverageRef, coverageInView] = useInView();
  const [detailsRef, detailsInView] = useInView();
  
  // GSAP animations
  useStatCardsAnimation();
  useAboutAnimation();
  
  // Counter refs
  const hoursRef = useRef(null);
  const speakersRef = useRef(null);
  const languagesRef = useRef(null);
  const districtsRef = useRef(null);
  const statesRef = useRef(null);
  const transcribedRef = useRef(null);
  const imagesRef = useRef(null);
  
  // Counter animations
  useCounterAnimation(hoursRef, 31255, 2.5);
  useCounterAnimation(speakersRef, 156534, 2.8);
  useCounterAnimation(languagesRef, 109, 1.5);
  useCounterAnimation(districtsRef, 165, 1.8);
  useCounterAnimation(statesRef, 31, 1.5);
  useCounterAnimation(transcribedRef, 2043, 2.0);
  useCounterAnimation(imagesRef, 288429, 2.2);

  // Format the data
  const totalDuration = formatForDisplay(stats?.total_duration || "31,255.10 hrs", false);
  const totalSpeakers = formatForDisplay(stats?.total_speakers || "156,534", false);
  const totalLanguages = formatForDisplay(stats?.total_languages || "109", false);
  const transcriptionDuration = formatForDisplay(stats?.transcription_duration || "2,043.39 hrs", false);
  const totalDistricts = formatForDisplay(stats?.total_districts || "165", false);
  const totalStates = formatForDisplay(stats?.total_states || "31", false);
  const totalImages = formatForDisplay(stats?.total_images || stats?.image_count || "288,429", false);
  const totalFiles = stats?.total_files || 22034051;
  
  // Extract percentages for gender split
  const maleAudioRaw = stats?.male_audio || "45.57%";
  const femaleAudioRaw = stats?.female_audio || "54.37%";
  const malePercent = parseFloat(maleAudioRaw.match(/[\d.]+/)?.[0] || 45.6);
  const femalePercent = parseFloat(femaleAudioRaw.match(/[\d.]+/)?.[0] || 54.4);

  return (
    <>
      {/* ─── Impact Numbers Section ─── */}
      <section id="impact" className="relative" style={{ background: 'transparent', padding: '100px 0' }}>
        <WaveformDivider color="spectral" height={30} className="absolute top-0 left-0 right-0" />

        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          {/* Section Header */}
          <div className="text-center mb-12">
            <span 
              className="inline-block font-mono font-bold tracking-[0.3em] uppercase mb-6 text-[#4285F4]"
              style={{ 
                fontSize: '14px',
              }}
            >
              Impact
            </span>
            <h2 
              className="font-display font-bold mb-6"
              style={{ 
                fontSize: 'clamp(3rem, 7vw, 5rem)',
                color: '#0F172A',
                fontWeight: 700,
              }}
            >
              India's Voice, In Numbers
            </h2>
            <p 
              className="text-[#64748B] text-lg sm:text-xl max-w-2xl mx-auto"
            >
              The largest open-source speech dataset of Indian languages
            </p>
          </div>

          {/* 10 Boxes Grid */}
          <div 
            ref={heroRef}
            className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-6"
          >
            <StatCard number="31255.10 hr" label="Total Duration" inView={heroInView} delay={0} />
            <StatCard number="1,56,534" label="Total Speakers" inView={heroInView} delay={100} />
            <StatCard number="109" label="Total Languages" inView={heroInView} delay={200} />
            <StatCard number="2043.39 hr" label="Transcription Duration" inView={heroInView} delay={300} />
            <StatCard number="165" label="Districts Covered" inView={heroInView} delay={400} />
            
            <StatCard number="31" label="States & UT Covered" inView={heroInView} delay={500} />
            <StatCard number="288429" label="Total Images" inView={heroInView} delay={600} />
            <StatCard number="45.57 %" label="Male Audio" inView={heroInView} delay={700} />
            <StatCard number="54.37 %" label="Female Audio" inView={heroInView} delay={800} />
            <StatCard number="2,20,34,051" label="Total Files" inView={heroInView} delay={900} />
          </div>
        </div>

        <WaveformDivider color="spectral" height={30} className="absolute bottom-0 left-0 right-0" />
      </section>

      {/* ─── About / Mission ─── */}
      <section id="About" aria-label="About Project VAANI" className="about-section py-32 sm:py-48" style={{ background: 'transparent' }}>
        <Container>
          <div className="grid lg:grid-cols-5 gap-16 lg:gap-24 items-center">
            {/* Left: Text (60%) */}
            <div className="about-text lg:col-span-3 space-y-10">
              <span className="inline-flex items-center gap-3 font-mono text-sm tracking-[0.3em] uppercase text-[#4285F4] font-bold">
                <span className="w-8 h-px bg-[#4285F4]/30" />
                About
              </span>
              <h2 className="font-display text-5xl sm:text-7xl lg:text-8xl font-bold text-[#0F172A] tracking-tight leading-[1.05]">
                Mapping India's <br/>
                <span className="text-transparent bg-clip-text bg-gradient-to-r from-[#0F172A] via-[#334155] to-[#64748B]">Linguistic DNA</span>
              </h2>
              <p className="text-[#334155] text-xl sm:text-2xl leading-[1.6] max-w-3xl font-light">
                India's billion+ citizens speak in hundreds of languages and thousands of dialects yet most language AI is trained on a fraction of this diversity. <span className="text-[#0F172A] font-medium">Project Vaani is changing that.</span> We're building a meticulously curated, open-source speech corpus spanning every district in India, capturing the authentic way Indians speak—not textbook language, but real voices from real communities.
              </p>

              {/* Tech cards */}
              <div className="tech-cards flex flex-wrap gap-3 pt-4">
                {[
                  { code: 'ASR', label: 'Automatic Speech Recognition' },
                  { code: 'SST', label: 'Speech-to-Speech Translation' },
                  { code: 'NLU', label: 'Natural Language Understanding' },
                ].map((tech) => (
                  <div
                    key={tech.code}
                    className="rounded-xl px-5 py-3 flex items-center gap-3 bg-[#FFFFFF] border border-[rgba(15,23,42,0.08)] hover:bg-[#F8FAFC] transition-colors"
                  >
                    <div className="flex items-end gap-[2px] h-4" aria-hidden="true">
                      {[0.6, 1, 0.4, 0.8].map((h, i) => (
                        <div
                          key={i}
                          className="w-[2px] rounded-full bg-[#4285F4]/50 soundwave-bar"
                          style={{ height: `${h * 100}%`, animationDelay: `${i * 0.15}s` }}
                        />
                      ))}
                    </div>
                    <div>
                      <span className="font-mono text-xs text-[#4285F4] font-bold">{tech.code}</span>
                      <span className="text-xs text-[#64748B] ml-2">{tech.label}</span>
                    </div>
                  </div>
                ))}
              </div>
            </div>

            {/* Right: Language Cube (40%) */}
            <div className="about-visual lg:col-span-2">
              <div style={{ width: '100%', display: 'flex', justifyContent: 'center' }}>
                <VoiceWaveHero />
              </div>
            </div>
          </div>
        </Container>
      </section>
    </>
  );
}
