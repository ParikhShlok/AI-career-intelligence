import { useEffect, useRef, useState } from "react";

const BG_IMAGE_1 =
  "https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20260609_195923_b0ba8ace-1d1d-4f2c-9a28-1ab84b330680.png&w=1280&q=85";
const BG_IMAGE_2 =
  "https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20260609_201152_bba90a12-bf12-459f-91f0-51f237dbaf3b.png&w=1280&q=85";
const SPOTLIGHT_R = 260;

function RevealLayer({ image, cursorX, cursorY }) {
  const canvasRef = useRef(null);
  const revealRef = useRef(null);

  useEffect(() => {
    const canvas = canvasRef.current;

    function sizeCanvas() {
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;
    }

    sizeCanvas();
    window.addEventListener("resize", sizeCanvas);

    return () => window.removeEventListener("resize", sizeCanvas);
  }, []);

  useEffect(() => {
    const canvas = canvasRef.current;
    const reveal = revealRef.current;

    if (!canvas || !reveal) {
      return;
    }

    const context = canvas.getContext("2d");
    context.clearRect(0, 0, canvas.width, canvas.height);

    const gradient = context.createRadialGradient(
      cursorX,
      cursorY,
      0,
      cursorX,
      cursorY,
      SPOTLIGHT_R
    );

    gradient.addColorStop(0, "rgba(255,255,255,1)");
    gradient.addColorStop(0.4, "rgba(255,255,255,1)");
    gradient.addColorStop(0.6, "rgba(255,255,255,0.75)");
    gradient.addColorStop(0.75, "rgba(255,255,255,0.4)");
    gradient.addColorStop(0.88, "rgba(255,255,255,0.12)");
    gradient.addColorStop(1, "rgba(255,255,255,0)");

    context.fillStyle = gradient;
    context.beginPath();
    context.arc(cursorX, cursorY, SPOTLIGHT_R, 0, Math.PI * 2);
    context.fill();

    const mask = `url(${canvas.toDataURL()})`;
    reveal.style.maskImage = mask;
    reveal.style.webkitMaskImage = mask;
  }, [cursorX, cursorY]);

  return (
    <>
      <canvas ref={canvasRef} className="lithos-reveal-canvas" />
      <div
        ref={revealRef}
        className="lithos-reveal-layer"
        style={{ backgroundImage: `url(${image})` }}
      />
    </>
  );
}

export default function HomePage() {
  const mouse = useRef({ x: -999, y: -999 });
  const smooth = useRef({ x: -999, y: -999 });
  const rafRef = useRef(null);
  const [cursorPos, setCursorPos] = useState({ x: -999, y: -999 });

  useEffect(() => {
    function handleMouseMove(event) {
      mouse.current = { x: event.clientX, y: event.clientY };
    }

    function animate() {
      smooth.current.x += (mouse.current.x - smooth.current.x) * 0.1;
      smooth.current.y += (mouse.current.y - smooth.current.y) * 0.1;
      setCursorPos({ x: smooth.current.x, y: smooth.current.y });
      rafRef.current = requestAnimationFrame(animate);
    }

    window.addEventListener("mousemove", handleMouseMove);
    rafRef.current = requestAnimationFrame(animate);

    return () => {
      window.removeEventListener("mousemove", handleMouseMove);
      cancelAnimationFrame(rafRef.current);
    };
  }, []);

  return (
    <div className="lithos-root">
      <nav className="lithos-nav">
        <div className="lithos-brand">
          <svg width="26" height="26" viewBox="0 0 256 256" fill="#ffffff" aria-hidden="true">
            <path d="M 256 256 L 128 256 L 0 128 L 128 128 Z M 256 128 L 128 128 L 0 0 L 128 0 Z" />
          </svg>
          <span>Lithos</span>
        </div>
        <div className="lithos-nav-pill" aria-label="Primary navigation">
          <button className="is-active" type="button">
            Course
          </button>
          <button type="button">Field Guides</button>
          <button type="button">Geology</button>
          <button type="button">Plans</button>
          <button type="button">Live Tour</button>
        </div>
        <button className="lithos-sign-up" type="button">
          Sign Up
        </button>
        <button className="lithos-menu" type="button" aria-label="Open menu">
          <span />
          <span />
        </button>
      </nav>

      <section className="lithos-hero" style={{ height: "100dvh" }}>
        <div
          className="lithos-base-image hero-zoom"
          style={{ backgroundImage: `url(${BG_IMAGE_1})` }}
        />
        <RevealLayer image={BG_IMAGE_2} cursorX={cursorPos.x} cursorY={cursorPos.y} />

        <div className="lithos-heading">
          <h1>
            <span
              className="font-playfair hero-anim hero-reveal"
              style={{ animationDelay: "0.25s", letterSpacing: "-0.05em" }}
            >
              Layers hold
            </span>
            <span
              className="hero-anim hero-reveal"
              style={{ animationDelay: "0.42s", letterSpacing: "-0.08em" }}
            >
              tales of time
            </span>
          </h1>
        </div>

        <div className="lithos-bottom-left hero-anim hero-fade" style={{ animationDelay: "0.7s" }}>
          <p>
            Every layer of sediment records a chapter of our planet, from ancient seabeds to
            drifting ash, layered across millions of years beneath us.
          </p>
        </div>

        <div className="lithos-bottom-right hero-anim hero-fade" style={{ animationDelay: "0.85s" }}>
          <p>
            Our interactive maps let you peel back the crust to trace how stones, fossils, and deep
            time combine to shape the ground beneath your feet.
          </p>
          <button type="button">Start Digging</button>
        </div>
      </section>
    </div>
  );
}
