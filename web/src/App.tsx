import { useCallback, useState } from "react";
import { forgetKey, getKey } from "./api";
import { Builder } from "./Builder";
import { SignIn } from "./SignIn";

export function App() {
  const [signedIn, setSignedIn] = useState(getKey() !== null);

  const signOut = useCallback(() => {
    forgetKey();
    setSignedIn(false);
  }, []);

  if (!signedIn) return <SignIn onSignedIn={() => setSignedIn(true)} />;
  return <Builder onSignOut={signOut} />;
}
