import type { ReactNode } from "react";

const icon = (paths: ReactNode) => (
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
    {paths}
  </svg>
);

export const plus = icon(<path d="M12 5v14M5 12h14" />);
export const send = icon(<path d="M12 19V5M6 11l6-6 6 6" />);
export const trash = icon(<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13" />);
export const reload = icon(<path d="M20 11a8 8 0 1 0-2.3 6.3M20 4v7h-7" />);
export const external = icon(<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6" />);
export const download = icon(<path d="M12 4v11M7 11l5 5 5-5M5 20h14" />);
export const signOut = icon(<path d="M10 4H5v16h5M15 8l4 4-4 4M19 12H9" />);
