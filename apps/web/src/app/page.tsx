import { HeroSceneLoader } from "@/components/three/hero-scene-loader";

export default function Home() {
  return (
    <main className="mx-auto grid min-h-dvh max-w-6xl items-center gap-12 px-6 py-16 md:grid-cols-2">
      <div className="space-y-5">
        <p className="font-mono text-sm tracking-widest text-muted-foreground">ORKESTR</p>
        <h1 className="text-4xl font-semibold tracking-tight text-balance md:text-5xl">
          AI-coordinated work. Human-powered execution.
        </h1>
        <p className="max-w-md text-muted-foreground">
          Development environment ready. Product features are not built yet.
        </p>
      </div>
      <div className="aspect-square w-full">
        <HeroSceneLoader />
      </div>
    </main>
  );
}
