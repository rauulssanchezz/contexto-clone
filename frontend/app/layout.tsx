import './globals.css';
import type { ReactNode } from 'react';

export const metadata = {
  title: 'Sinónimo diario',
  description: 'Adivina la palabra secreta por su cercanía semántica',
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="es">
      <body>{children}</body>
    </html>
  );
}
