import { useState } from "react";
import { getKey } from "./api";
import { Builder } from "./Builder";
import { SignIn } from "./SignIn";

export function App() {
  const [signedIn, setSignedIn] = useState(getKey() !== null);

  if (!signedIn) return <SignIn onSignedIn={() => setSignedIn(true)} />;
  return <Builder />;
}
