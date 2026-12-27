"use client";

import dynamic from "next/dynamic";

// Three.js stays out of the server bundle and loads only where a scene is shown.
export const HeroSceneLoader = dynamic(() => import("./hero-scene"), { ssr: false });
