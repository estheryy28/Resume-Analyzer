"use client";

import dynamic from "next/dynamic";
import { FileUpload } from "@/components/ui/file-upload";

// Dynamic import with SSR disabled - Three.js only works in the browser
const AnoAI = dynamic(() => import("@/components/ui/animated-shader-background"), {
  ssr: false,
});

export default function Home() {
  return (
    <main className="w-full min-h-screen bg-black overflow-x-hidden relative flex flex-col justify-center pb-20">
      <div className="absolute inset-0 z-0 h-screen w-full">
        <AnoAI />
      </div>
      
      <div className="relative z-10 w-full flex flex-col items-center justify-center mt-20 px-4">
        <h1 className="text-white text-6xl font-bold tracking-tight mb-2 drop-shadow-2xl">StyleMe AI</h1>
        <p className="text-white/60 mb-8 max-w-lg text-center">
          Upload your resume below to get instant AI-powered feedback, skill gap analysis, and a personalized career roadmap.
        </p>
        <FileUpload />
      </div>
    </main>
  );
}
