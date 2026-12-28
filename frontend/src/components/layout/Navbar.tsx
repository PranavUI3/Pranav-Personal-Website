"use client";

import { useState } from "react";
import Link from "next/link";
import { Menu, X, ArrowUpRight, Sparkles } from "lucide-react";
import ThemeToggle from "@/components/ui/ThemeToggle";
import Container from "@/components/ui/Container";

const navLinks = [
  { name: "Home", href: "/" },
  { name: "About", href: "/about" },
  { name: "Projects", href: "/projects" },
  { name: "Certificates", href: "/certificates" },
  { name: "Contact", href: "/contact" },
];

export default function Navbar() {
  const [menuOpen, setMenuOpen] = useState(false);

  const closeMenu = () => setMenuOpen(false);

  return (
    <header className="sticky top-0 z-50 border-b border-border glass">
      <Container>
        <nav className="flex h-20 items-center justify-between">
          {/* Logo */}
          <Link
            href="/"
            onClick={closeMenu}
            className="flex items-center gap-3"
          >
            <div className="flex h-10 w-10 items-center justify-center rounded-xl gradient-bg shadow-lg shadow-primary/20">
              <span className="text-xl font-bold text-white">P</span>
            </div>

            <div className="flex flex-col">
              <span className="text-base font-bold tracking-tight">
                Pranav Sharma
              </span>
              <span className="text-xs text-muted">Developer Portfolio</span>
            </div>
          </Link>

          {/* Desktop Navigation */}
          <div className="hidden items-center gap-8 md:flex">
            {navLinks.map((link) => (
              <Link
                key={link.name}
                href={link.href}
                className="text-sm font-medium text-muted transition-colors duration-200 hover:text-primary"
              >
                {link.name}
              </Link>
            ))}
          </div>

          {/* Actions */}
          <div className="flex items-center gap-3">
            <ThemeToggle />

            <Link
              href="/assistant"
              className="hidden items-center gap-2 rounded-full bg-gradient-to-r from-blue-500 to-purple-600 px-4 py-2 text-sm font-semibold text-white shadow-md shadow-purple-500/10 transition-all duration-300 hover:-translate-y-0.5 hover:shadow-lg md:inline-flex"
            >
              <Sparkles size={15} />
              Ask AI
            </Link>

            <Link
              href="/contact"
              aria-label="Contact"
              className="hidden items-center gap-2 rounded-xl gradient-button px-4 py-2.5 text-sm font-semibold md:inline-flex"
            >
              <ArrowUpRight size={16} />
            </Link>

            {/* Mobile menu button */}
            <button
              type="button"
              onClick={() => setMenuOpen(!menuOpen)}
              aria-label={menuOpen ? "Close menu" : "Open menu"}
              aria-expanded={menuOpen}
              className="flex h-10 w-10 items-center justify-center rounded-xl border border-border md:hidden"
            >
              {menuOpen ? <X size={21} /> : <Menu size={21} />}
            </button>
          </div>
        </nav>

        {/* Mobile Navigation */}
        {menuOpen && (
          <div className="border-t border-border py-5 md:hidden">
            <div className="flex flex-col gap-2">
              {navLinks.map((link) => (
                <Link
                  key={link.name}
                  href={link.href}
                  onClick={closeMenu}
                  className="rounded-lg px-4 py-3 text-sm font-medium text-muted transition-colors hover:bg-surface-secondary hover:text-primary"
                >
                  {link.name}
                </Link>
              ))}

              <Link
                href="/assistant"
                onClick={closeMenu}
                className="mt-2 flex items-center justify-center gap-2 rounded-full bg-gradient-to-r from-blue-500 to-purple-600 px-4 py-3 text-sm font-semibold text-white shadow-md shadow-purple-500/10 transition-all duration-300 hover:shadow-lg"
              >
                <Sparkles size={15} />
                Ask AI
              </Link>

              <Link
                href="/contact"
                onClick={closeMenu}
                className="flex items-center justify-center gap-2 rounded-xl gradient-button px-4 py-3 text-sm font-semibold"
              >
                Let&apos;s Talk
                <ArrowUpRight size={16} />
              </Link>
            </div>
          </div>
        )}
      </Container>
    </header>
  );
}