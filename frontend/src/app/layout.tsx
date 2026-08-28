import type { Metadata } from "next";

import "./globals.css";

export const metadata: Metadata = {
  title: "Commerce AI",
  description:
    "AI-native business operating system for Facebook commerce",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
