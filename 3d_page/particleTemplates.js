import * as THREE from 'three';

export function heartShape(count = 3000) {
  const positions = new Float32Array(count * 3);

  for (let i = 0; i < count; i++) {
    const t = Math.random() * Math.PI * 2;
    const x = 16 * Math.pow(Math.sin(t), 3);
    const y = 13 * Math.cos(t) - 5 * Math.cos(2*t);
    const z = (Math.random() - 0.5) * 5;

    positions.set([x, y, z], i * 3);
  }
  return positions;
}

export function flowerShape(count = 3000) {
  const positions = new Float32Array(count * 3);
  for (let i = 0; i < count; i++) {
    const r = Math.sin(5 * Math.random() * Math.PI);
    const angle = Math.random() * Math.PI * 2;

    positions.set([
      r * Math.cos(angle) * 10,
      r * Math.sin(angle) * 10,
      (Math.random() - 0.5) * 5
    ], i * 3);
  }
  return positions;
}

export function saturnShape(count = 4000) {
  const positions = new Float32Array(count * 3);
  for (let i = 0; i < count; i++) {
    const angle = Math.random() * Math.PI * 2;
    const radius = 10 + Math.random() * 5;

    positions.set([
      Math.cos(angle) * radius,
      (Math.random() - 0.5) * 2,
      Math.sin(angle) * radius
    ], i * 3);
  }
  return positions;
}

export function fireworksShape(count = 3000) {
  const positions = new Float32Array(count * 3);
  for (let i = 0; i < count; i++) {
    const dir = new THREE.Vector3(
      Math.random() - 0.5,
      Math.random() - 0.5,
      Math.random() - 0.5
    ).normalize().multiplyScalar(Math.random() * 20);

    positions.set([dir.x, dir.y, dir.z], i * 3);
  }
  return positions;
}
