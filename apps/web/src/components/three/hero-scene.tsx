"use client";

import { Canvas, useFrame } from "@react-three/fiber";
import { useRef } from "react";
import type { Group } from "three";

function Lattice() {
  const group = useRef<Group>(null);
  useFrame((_, delta) => {
    if (group.current) group.current.rotation.y += delta * 0.12;
  });
  return (
    <group ref={group}>
      <mesh>
        <icosahedronGeometry args={[1.6, 1]} />
        <meshBasicMaterial color="#3b6cf6" wireframe transparent opacity={0.45} />
      </mesh>
      <mesh>
        <icosahedronGeometry args={[0.7, 0]} />
        <meshBasicMaterial color="#9b7be8" wireframe transparent opacity={0.6} />
      </mesh>
    </group>
  );
}

/** Decorative only. Renders a single frame when the user prefers reduced motion. */
export default function HeroScene() {
  const still = typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  return (
    <Canvas aria-hidden dpr={[1, 2]} frameloop={still ? "demand" : "always"} camera={{ position: [0, 0, 4.5] }}>
      <Lattice />
    </Canvas>
  );
}
