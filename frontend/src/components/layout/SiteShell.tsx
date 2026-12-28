
"use client";

import { usePathname } from "next/navigation";
import Navbar from "./Navbar";

interface SiteShellProps {
  children: React.ReactNode;
}

export default function SiteShell({ children }: SiteShellProps) {
  const pathname = usePathname();

  const isAssistantPage = pathname === "/assistant";

  return (
    <>
      {!isAssistantPage && <Navbar />}
      {children}
    </>
  );
}
