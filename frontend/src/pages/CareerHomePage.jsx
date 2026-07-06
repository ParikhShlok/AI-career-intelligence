import { useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import "./CareerHomePage.css";

const SPOTLIGHT_R = 260;

const skillTags = ["React", "Python", "SQL", "Django", "ML", "DSA"];
const jobRows = [
  { role: "Full Stack Developer", match: "92%" },
  { role: "Data Analyst", match: "84%" },
  { role: "ML Engineer", match: "78%" },
];

function RevealLayer({ cursorX, cursorY }) {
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
      <canvas ref={canvasRef} className="career-reveal-canvas" />
      <div ref={revealRef} className="career-reveal-layer">
        <div className="career-reveal-grid">
          <div className="career-reveal-card career-reveal-card-main">
            <span>Employability Confidence</span>
            <strong>88.5%</strong>
            <div className="career-meter">
              <span />
            </div>
          </div>
          <div className="career-reveal-card">
            <span>Recommended Role</span>
            <strong>Full Stack Developer</strong>
          </div>
          <div className="career-reveal-card">
            <span>Salary Projection</span>
            <strong>7.5 - 10.5 LPA</strong>
          </div>
        </div>
      </div>
    </>
  );
}

function CareerScene() {
  return (
    <div className="career-scene hero-zoom" aria-hidden="true">
      <div className="career-grid-lines" />
      <div className="career-orbit career-orbit-one" />
      <div className="career-orbit career-orbit-two" />
      <div className="career-dashboard">
        <div className="career-panel career-resume-panel">
          <div className="career-panel-header">
            <span>Resume parsed</span>
            <strong>Live</strong>
          </div>
          <div className="career-resume-lines">
            <span />
            <span />
            <span />
          </div>
          <div className="career-tags">
            {skillTags.map((skill) => (
              <span key={skill}>{skill}</span>
            ))}
          </div>
        </div>

        <div className="career-panel career-score-panel">
          <div className="career-score-ring">
            <span>86</span>
          </div>
          <div>
            <span>Profile Score</span>
            <strong>Ready for screening</strong>
          </div>
        </div>

        <div className="career-panel career-jobs-panel">
          <div className="career-panel-header">
            <span>Top job matches</span>
            <strong>10 roles</strong>
          </div>
          {jobRows.map((job) => (
            <div className="career-job-row" key={job.role}>
              <span>{job.role}</span>
              <strong>{job.match}</strong>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}

export default function CareerHomePage() {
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
    <div className="career-root">
      <nav className="career-nav">
        <Link className="career-brand" to="/">
          <svg width="28" height="28" viewBox="0 0 256 256" fill="none" aria-hidden="true">
            <path d="M128 18 234 79v98l-106 61L22 177V79L128 18Z" fill="#ffffff" />
            <path
              d="M77 142h102M77 106h102M128 67v122"
              stroke="#0d1321"
              strokeLinecap="round"
              strokeWidth="18"
            />
          </svg>
          <span>Career Intelligence</span>
        </Link>

        <div className="career-nav-pill" aria-label="Primary navigation">
          <Link className="is-active" to="/">
            Overview
          </Link>
          <Link to="/resumes">Resume</Link>
          <Link to="/jobs">Jobs</Link>
          <Link to="/matching">Match</Link>
          <Link to="/prediction">Predict</Link>
        </div>

        <Link className="career-sign-up" to="/register">
          Sign Up
        </Link>
        <Link className="career-menu" to="/login" aria-label="Login">
          <span />
          <span />
        </Link>
      </nav>

      <section className="career-hero" style={{ height: "100dvh" }}>
        <CareerScene />
        <RevealLayer cursorX={cursorPos.x} cursorY={cursorPos.y} />

        <div className="career-heading">
          <h1>
            <span
              className="font-playfair hero-anim hero-reveal"
              style={{ animationDelay: "0.25s", letterSpacing: "-0.05em" }}
            >
              Decode your
            </span>
            <span
              className="hero-anim hero-reveal"
              style={{ animationDelay: "0.42s", letterSpacing: "-0.08em" }}
            >
              career signal
            </span>
          </h1>
        </div>

        <div className="career-bottom-left hero-anim hero-fade" style={{ animationDelay: "0.7s" }}>
          <p>
            Upload a resume and turn scattered skills, projects, internships, and education into a
            clear readiness profile recruiters can understand.
          </p>
        </div>

        <div className="career-bottom-right hero-anim hero-fade" style={{ animationDelay: "0.85s" }}>
          <p>
            Compare your profile with live job demand, uncover missing skills, predict employability,
            and estimate the role and salary range you are closest to.
          </p>
          <div className="career-hero-actions">
            <Link to="/register">Start Analysis</Link>
            <Link to="/login">Login</Link>
          </div>
        </div>
      </section>
    </div>
  );
}