import { useEffect, useRef, useState } from "react";
import "./IntroExperience.css";

type Phase = "video" | "logo" | "leaving";

interface IntroExperienceProps {
  onComplete: () => void;
}

export default function IntroExperience({ onComplete }: IntroExperienceProps) {
  const [phase, setPhase] = useState<Phase>("video");
  const videoRef = useRef<HTMLVideoElement>(null);
  const advancedRef = useRef(false);

  const advanceToLogo = () => {
    if (advancedRef.current) return;
    advancedRef.current = true;
    setPhase("logo");
  };

  useEffect(() => {
    const video = videoRef.current;
    if (!video) return;

    video.play().catch(() => {
      // Autoplay blocked — move straight to the logo moment rather than
      // stalling on a frozen frame.
      advanceToLogo();
    });
  }, []);

  useEffect(() => {
    if (phase !== "logo") return;
    const t = window.setTimeout(() => setPhase("leaving"), 1500);
    return () => window.clearTimeout(t);
  }, [phase]);

  useEffect(() => {
    if (phase !== "leaving") return;
    const t = window.setTimeout(onComplete, 700);
    return () => window.clearTimeout(t);
  }, [phase, onComplete]);

  return (
    <div className={`intro intro--${phase}`} aria-hidden={phase === "leaving"}>
      <div className="intro__video-layer">
        <video
          ref={videoRef}
          className="intro__video"
          src="/assets/videos/bharat-nexus-intro.mp4"
          muted
          playsInline
          autoPlay
          onEnded={advanceToLogo}
          onError={advanceToLogo}
        />
        <div className="intro__scrim" />
      </div>

      <div className="intro__logo-layer">
        <img
          src="/assets/brand/bn-emblem.png"
          alt="Bharat Nexus"
          className="intro__emblem"
          draggable={false}
        />
      </div>

      {phase === "video" && (
        <button
          type="button"
          className="intro__skip"
          onClick={advanceToLogo}
        >
          Skip Intro
        </button>
      )}
    </div>
  );
}
