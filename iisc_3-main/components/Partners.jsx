import Image from 'next/image';
import { Container } from './Container';
import { useInView } from '../hooks/useInView';
import Logo1 from '../assets/ShaipLogo.png';
import Logo2 from '../assets/Megdaplogo.png';
import Logo3 from '../assets/Karya-Logo.png';
import Logo4 from '../assets/GcsLogo.png';
import Logo7 from '../assets/GtsLogo.png';
import MeityLogo from '../assets/Meity.png';
import NewronLogo from '../assets/newron-logo2x.png';
import ConvozenLogo from '../assets/ConvozenLogo.png';
import MWireLogo from '../assets/MWireLogo.png';

const partners = [
  { src: Logo4, alt: "Google Cloud", width: 160 },
  { src: Logo2, alt: "Megdap", width: 160 },
  { src: Logo3, alt: "Karya", width: 160 },
  { src: Logo1, alt: "Shaip", width: 160 },
  { src: Logo7, alt: "GTS", width: 160 },
];

export function Partners() {
  const [headRef, headInView] = useInView();
  const [logosRef, logosInView] = useInView();

  return (
    <section id="partners" className="py-20" style={{ background: 'transparent' }}>
      <Container>
        <div
          ref={headRef}
          style={{
            opacity: headInView ? 1 : 0,
            transform: headInView ? 'translateY(0)' : 'translateY(24px)',
            transition: 'opacity 0.7s ease, transform 0.7s ease',
          }}
          className="text-center mb-14"
        >
          <span className="inline-flex items-center gap-2 font-mono text-sm tracking-widest uppercase text-[#4285F4] mb-4">
            Our Ecosystem
          </span>
          <h2 className="font-display text-4xl sm:text-5xl lg:text-6xl font-bold text-[#0F172A] tracking-tight leading-tight mb-4">
            Our Partners
          </h2>
          <p className="text-[#64748B] text-lg max-w-2xl mx-auto">
            Collaboration across industries to build the future of voice AI in India.
          </p>
        </div>

        <div
          ref={logosRef}
          className="relative py-8"
          style={{
            opacity: logosInView ? 1 : 0,
            transition: 'opacity 0.8s ease 0.2s',
          }}
        >
          <div className="flex flex-nowrap justify-start sm:justify-between gap-8 md:gap-12 lg:gap-16 items-center max-w-6xl mx-auto w-full overflow-x-auto pb-4 no-scrollbar">
            {partners.map((p, i) => (
              <div
                key={p.alt}
                className="flex-shrink-0 flex items-center justify-center grayscale opacity-80 hover:grayscale-0 hover:opacity-100 transition-all duration-500 hover:scale-105"
              >
                <Image
                  src={p.src}
                  alt={p.alt}
                  width={p.width}
                  height={80}
                  className="object-contain h-12 sm:h-16 w-auto"
                />
              </div>
            ))}
          </div>
        </div>
      </Container>
    </section>
  );
}
