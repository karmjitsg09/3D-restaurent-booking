import { useEffect, useMemo, useRef, useState } from 'react';
import { useFrame } from '@react-three/fiber';
import { Sky } from '@react-three/drei';
import * as THREE from 'three';

// Blender Z-up (x, y, z) -> glTF/Three Y-up (x, z, -y)
const blenderToApp = (p) => [p[0], p[2], -p[1]];

const DEFAULT_MANIFEST = {
  sky: {
    sunElevationDeg: 32,
    sunRotationDeg: 155,
    turbidity: 5.0,
    rayleigh: 1.4,
    mieCoefficient: 0.008,
    mieDirectionalG: 0.84,
    sunPosition: [18, 22, 14],
  },
  waterSurfaces: ['water_surface', 'water_surface_indoor'],
  volumetricShafts: [],
  shadowMap: { enabled: true, size: 2048 },
};

export function useStage3Manifest() {
  const [manifest, setManifest] = useState(DEFAULT_MANIFEST);
  useEffect(() => {
    let live = true;
    fetch('/stage-3/scene-effects.json')
      .then((r) => (r.ok ? r.json() : null))
      .then((j) => { if (live && j) setManifest({ ...DEFAULT_MANIFEST, ...j }); })
      .catch(() => {});
    return () => { live = false; };
  }, []);
  return manifest;
}

// ---------------------------------------------------------------------------
// Animated GLSL water shader (ripples + fresnel + sun glint)
// ---------------------------------------------------------------------------
const waterVertex = /* glsl */ `
  uniform float uTime;
  varying vec3 vWorldPos;
  varying vec3 vNormalW;
  varying vec2 vUv;

  float wave(vec2 p, float t) {
    return 0.012 * sin(p.x * 3.2 + t * 1.35)
         + 0.009 * sin(p.y * 4.7 - t * 1.10)
         + 0.006 * sin((p.x + p.y) * 6.1 + t * 1.85);
  }

  void main() {
    vUv = uv;
    vec3 p = position;
    float h = wave(p.xz, uTime);
    p.y += h;
    float e = 0.06;
    float dx = (wave(p.xz + vec2(e, 0.0), uTime) - wave(p.xz - vec2(e, 0.0), uTime)) / (2.0 * e);
    float dz = (wave(p.xz + vec2(0.0, e), uTime) - wave(p.xz - vec2(0.0, e), uTime)) / (2.0 * e);
    vec3 n = normalize(vec3(-dx, 1.0, -dz));
    vec4 wp = modelMatrix * vec4(p, 1.0);
    vWorldPos = wp.xyz;
    vNormalW = normalize(mat3(modelMatrix) * n);
    gl_Position = projectionMatrix * viewMatrix * wp;
  }
`;

const waterFragment = /* glsl */ `
  uniform float uTime;
  uniform vec3 uDeep;
  uniform vec3 uShallow;
  uniform vec3 uSunDir;
  varying vec3 vWorldPos;
  varying vec3 vNormalW;
  varying vec2 vUv;

  void main() {
    vec3 V = normalize(cameraPosition - vWorldPos);
    float ripple = 0.5 + 0.5 * sin(vWorldPos.x * 5.5 + vWorldPos.z * 3.8 + uTime * 1.7)
                       * sin(vWorldPos.z * 6.2 - uTime * 1.25);
    vec3 N = normalize(vNormalW + 0.08 * vec3(
      sin(vWorldPos.x * 11.0 + uTime * 2.1),
      0.0,
      cos(vWorldPos.z * 9.0 - uTime * 1.6)));
    float fresnel = pow(1.0 - max(dot(V, N), 0.0), 3.0);
    vec3 L = normalize(uSunDir);
    vec3 H = normalize(L + V);
    float spec = pow(max(dot(N, H), 0.0), 96.0);
    float caustic = pow(0.5 + 0.5 * sin(vWorldPos.x * 9.0 + uTime * 1.4)
                                 * cos(vWorldPos.z * 8.0 - uTime * 1.1), 6.0);
    vec3 col = mix(uDeep, uShallow, 0.35 + 0.45 * ripple + 0.20 * fresnel);
    col += vec3(0.22, 0.45, 0.48) * caustic * 0.30;
    col += vec3(1.0, 0.92, 0.76) * spec * 1.5;
    col += vec3(0.62, 0.78, 0.86) * fresnel * 0.35;
    gl_FragColor = vec4(col, 0.92);
  }
`;

export function createWaterMaterial(sunPosition) {
  return new THREE.ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uDeep: { value: new THREE.Color('#07222b') },
      uShallow: { value: new THREE.Color('#1d6b78') },
      uSunDir: { value: new THREE.Vector3(...sunPosition).normalize() },
    },
    vertexShader: waterVertex,
    fragmentShader: waterFragment,
    transparent: true,
    depthWrite: true,
    side: THREE.DoubleSide,
  });
}

// ---------------------------------------------------------------------------
// Volumetric shaft shader (soft additive god-rays with drifting dust)
// ---------------------------------------------------------------------------
const shaftVertex = /* glsl */ `
  varying vec2 vUv;
  varying vec3 vNormalW;
  varying vec3 vWorldPos;
  void main() {
    vUv = uv;
    vec4 wp = modelMatrix * vec4(position, 1.0);
    vWorldPos = wp.xyz;
    vNormalW = normalize(mat3(modelMatrix) * normal);
    gl_Position = projectionMatrix * viewMatrix * wp;
  }
`;

const shaftFragment = /* glsl */ `
  uniform float uTime;
  uniform vec3 uColor;
  uniform float uOpacity;
  varying vec2 vUv;
  varying vec3 vNormalW;
  varying vec3 vWorldPos;

  void main() {
    vec3 V = normalize(cameraPosition - vWorldPos);
    float edge = pow(abs(dot(normalize(vNormalW), V)), 1.35);
    float along = smoothstep(0.0, 0.25, vUv.y) * (1.0 - smoothstep(0.45, 1.0, vUv.y));
    float dust = 0.84 + 0.16 * sin(vWorldPos.x * 3.0 + vWorldPos.y * 2.0 + uTime * 0.55)
                           * cos(vWorldPos.z * 2.7 - uTime * 0.35);
    float a = uOpacity * edge * along * dust;
    gl_FragColor = vec4(uColor * a, a);
  }
`;

function VolumetricShaft({ shaft }) {
  const matRef = useRef();
  const { geometry, quaternion, position } = useMemo(() => {
    const start = new THREE.Vector3(...blenderToApp(shaft.start));
    const end = new THREE.Vector3(...blenderToApp(shaft.end));
    const dir = end.clone().sub(start);
    const len = dir.length();
    const geo = new THREE.CylinderGeometry(
      shaft.radiusStart, shaft.radiusEnd, len, 24, 1, true
    );
    const q = new THREE.Quaternion().setFromUnitVectors(
      new THREE.Vector3(0, -1, 0), dir.normalize()
    );
    return { geometry: geo, quaternion: q, position: start.clone().add(end).multiplyScalar(0.5) };
  }, [shaft]);

  const material = useMemo(() => new THREE.ShaderMaterial({
    uniforms: {
      uTime: { value: 0 },
      uColor: { value: new THREE.Color('#ffe5b8') },
      uOpacity: { value: 0.15 },
    },
    vertexShader: shaftVertex,
    fragmentShader: shaftFragment,
    transparent: true,
    blending: THREE.AdditiveBlending,
    depthWrite: false,
    side: THREE.DoubleSide,
  }), []);

  useEffect(() => () => { geometry.dispose(); material.dispose(); }, [geometry, material]);
  useFrame(({ clock }) => { material.uniforms.uTime.value = clock.elapsedTime; });

  return <mesh geometry={geometry} material={material} position={position} quaternion={quaternion} renderOrder={4} />;
}

export function VolumetricShafts({ shafts }) {
  return <group name="Stage3_VolumetricShafts">
    {(shafts || []).map((s) => <VolumetricShaft key={s.name} shaft={s} />)}
  </group>;
}

// ---------------------------------------------------------------------------
// Sky lighting + shadow-casting sun + fog + interior warm fill
// ---------------------------------------------------------------------------
export default function SceneEffects({ manifest }) {
  const sky = manifest.sky || DEFAULT_MANIFEST.sky;
  const sunPos = sky.sunPosition || DEFAULT_MANIFEST.sky.sunPosition;
  const shadowSize = manifest.shadowMap?.size || 2048;

  return (
    <>
      <fogExp2 attach="fog" args={['#b8c8d2', 0.003]} />
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[12.5, -0.12, -8]} receiveShadow>
        <planeGeometry args={[220, 220]} />
        <meshStandardMaterial color="#4a4d52" roughness={0.95} metalness={0.02} />
      </mesh>
      <Sky
        distance={2000}
        sunPosition={sunPos}
        turbidity={sky.turbidity}
        rayleigh={sky.rayleigh}
        mieCoefficient={sky.mieCoefficient}
        mieDirectionalG={sky.mieDirectionalG}
      />
      <ambientLight intensity={0.28} />
      <hemisphereLight args={['#b6d4ea', '#3f3227', 0.65]} />
      <directionalLight
        castShadow
        position={sunPos}
        intensity={2.6}
        color="#fff2dc"
        shadow-mapSize-width={shadowSize}
        shadow-mapSize-height={shadowSize}
        shadow-camera-left={-26}
        shadow-camera-right={26}
        shadow-camera-top={26}
        shadow-camera-bottom={-26}
        shadow-camera-near={1}
        shadow-camera-far={95}
        shadow-bias={-0.0004}
        shadow-normalBias={0.025}
      />
      {/* Warm pendant / interior fill matching the Stage 3 Blender area lights */}
      <pointLight position={[8.5, 3.0, -9]} intensity={32} distance={16} decay={2} color="#ffd3a1" />
      <pointLight position={[20.5, 3.0, -9]} intensity={28} distance={16} decay={2} color="#ffd3a1" />
      <pointLight position={[19.5, 3.0, -2.6]} intensity={22} distance={14} decay={2} color="#ffe0b5" />
      <VolumetricShafts shafts={manifest.volumetricShafts} />
    </>
  );
}

export function applyStage3ToModel(root, manifest) {
  const waterNames = new Set(manifest.waterSurfaces || DEFAULT_MANIFEST.waterSurfaces);
  const waterMat = createWaterMaterial(manifest.sky?.sunPosition || DEFAULT_MANIFEST.sky.sunPosition);
  root.traverse((obj) => {
    if (!obj.isMesh) return;
    const n = obj.name || '';
    if (waterNames.has(n)) {
      obj.material = waterMat;
      obj.castShadow = false;
      obj.receiveShadow = true;
      obj.userData.stage3Water = true;
      return;
    }
    const noShadow = /glass|screen|clearance|VOL_shaft/i.test(n);
    obj.castShadow = !noShadow;
    obj.receiveShadow = !/clearance|VOL_shaft/i.test(n);
  });
  return waterMat;
}
