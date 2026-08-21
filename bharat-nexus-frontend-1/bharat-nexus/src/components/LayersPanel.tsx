import {
  Route,
  Droplets,
  Trees,
  Users,
  Building2,
  Mountain,
  X,
} from "lucide-react";
import { DATASET_CATALOG } from "../types/spatial";
import "./LayersPanel.css";

const ICONS: Record<string, React.ComponentType<{ size?: number; strokeWidth?: number }>> = {
  roads: Route,
  water: Droplets,
  landuse: Trees,
  population: Users,
  infrastructure: Building2,
  terrain: Mountain,
};

interface LayersPanelProps {
  open: boolean;
  onClose: () => void;
}

export default function LayersPanel({ open, onClose }: LayersPanelProps) {
  return (
    <aside className={`layers-panel ${open ? "is-open" : ""}`} aria-hidden={!open}>
      <div className="layers-panel__header">
        <div>
          <h2>Layers</h2>
          <p>Spatial datasets</p>
        </div>
        <button type="button" className="layers-panel__close" onClick={onClose} aria-label="Close layers">
          <X size={16} strokeWidth={2} />
        </button>
      </div>

      <ul className="layers-panel__list">
        {DATASET_CATALOG.map((dataset) => {
          const Icon = ICONS[dataset.id] ?? Route;
          return (
            <li key={dataset.id} className="layer-row">
              <span className="layer-row__icon">
                <Icon size={16} strokeWidth={1.8} />
              </span>
              <span className="layer-row__text">
                <span className="layer-row__name">{dataset.name}</span>
                <span className="layer-row__category">{dataset.category}</span>
              </span>
              <span className="layer-row__status">Coming soon</span>
            </li>
          );
        })}
      </ul>

      <div className="layers-panel__footer">
        Datasets connect here once verified sources are wired in.
      </div>
    </aside>
  );
}
