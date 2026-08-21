import { Search, Layers, Settings2 } from "lucide-react";
import "./Header.css";

interface HeaderProps {
  onOpenSearch: () => void;
  onToggleLayers: () => void;
  layersOpen: boolean;
}

export default function Header({ onOpenSearch, onToggleLayers, layersOpen }: HeaderProps) {
  return (
    <header className="app-header">
      <div className="app-header__brand">
        <img
          src="/assets/brand/bn-lockup.png"
          alt="Bharat Nexus"
          className="app-header__logo"
          draggable={false}
        />
        <span className="app-header__tagline">Spatial Decision Intelligence</span>
      </div>

      <div className="app-header__controls">
        <button type="button" className="hdr-btn hdr-btn--search" onClick={onOpenSearch}>
          <Search size={16} strokeWidth={2} />
          <span>Search a place, area, road…</span>
          <kbd className="hdr-btn__kbd">⌘K</kbd>
        </button>

        <button
          type="button"
          className={`hdr-btn hdr-btn--icon ${layersOpen ? "is-active" : ""}`}
          onClick={onToggleLayers}
          aria-pressed={layersOpen}
          aria-label="Layers"
        >
          <Layers size={17} strokeWidth={2} />
        </button>

        <button type="button" className="hdr-btn hdr-btn--icon" aria-label="Workspace settings">
          <Settings2 size={17} strokeWidth={2} />
        </button>
      </div>
    </header>
  );
}
