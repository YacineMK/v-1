import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { App } from "./App";
import "./styles.css";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <img className="backdrop" data-glisse-backdrop="" src="/backdrop.svg" alt="" />
    <App />
  </StrictMode>,
);
