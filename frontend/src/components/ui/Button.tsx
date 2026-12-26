
import Link from "next/link";
import type { ReactNode } from "react";

type ButtonVariant = "primary" | "secondary" | "outline";

interface ButtonProps {
  children: ReactNode;
  href?: string;
  variant?: ButtonVariant;
  className?: string;
  onClick?: () => void;
  type?: "button" | "submit" | "reset";
}

const variants: Record<ButtonVariant, string> = {
  primary:
    "gradient-button border border-transparent text-white",

  secondary:
    "bg-surface-secondary text-foreground hover:bg-surface-hover",

  outline:
    "border border-border text-foreground hover:border-primary hover:text-primary",
};

export default function Button({
  children,
  href,
  variant = "primary",
  className = "",
  onClick,
  type = "button",
}: ButtonProps) {
  const styles = `
    inline-flex items-center justify-center gap-2
    rounded-xl px-5 py-3 text-sm font-semibold
    transition-all duration-300
    ${variants[variant]}
    ${className}
  `;

  if (href) {
    return (
      <Link href={href} className={styles}>
        {children}
      </Link>
    );
  }

  return (
    <button
      type={type}
      onClick={onClick}
      className={styles}
    >
      {children}
    </button>
  );
}
