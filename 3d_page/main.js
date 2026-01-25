import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.158.0/build/three.module.js';
const debug = document.createElement('div');
debug.style.position = 'fixed';
debug.style.top = '10px';
debug.style.left = '10px';
debug.style.color = 'lime';
debug.style.fontFamily = 'monospace';
debug.style.zIndex = 999;
document.body.appendChild(debug);

const canvas = document.getElementById('three-canvas');

// Scene
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x000000);

// Camera
const camera = new THREE.PerspectiveCamera(
  60,
  window.innerWidth / window.innerHeight,
  0.1,
  1000
);
camera.position.z = 30;


// Renderer
const renderer = new THREE.WebGLRenderer({ canvas });
renderer.setSize(window.innerWidth, window.innerHeight);
document.body.appendChild(renderer.domElement);

// Geometry
const geometry = new THREE.BufferGeometry();
const count = 3000;
const positions = new Float32Array(count * 3);

for (let i = 0; i < count * 3; i++) {
  positions[i] = (Math.random() - 0.5) * 20;
}

geometry.setAttribute('position', new THREE.BufferAttribute(positions, 3));

// Material
const material = new THREE.PointsMaterial({
  size: 0.15,
  color: 0xff0055
});

// Points
const particles = new THREE.Points(geometry, material);
scene.add(particles);

// Animate
function animate() {
    // Scale particles with pinch
    particles.scale.setScalar(1 + gestureState.pinch * 2);

    // Color change with palm open
    if (gestureState.palmOpen) {
    material.color.setHSL(
        (performance.now() * 0.0002) % 1,
        1,
        0.5
    );
    }

    debug.innerText = `
    pinch: ${gestureState?.pinch?.toFixed(2)}
    palmOpen: ${gestureState?.palmOpen}
    `;

  requestAnimationFrame(animate);
  particles.rotation.y += 0.002;
  renderer.render(scene, camera);
}



animate();
const video = document.createElement('video');
video.autoplay = true;
video.playsInline = true;

navigator.mediaDevices.getUserMedia({ video: true })
  .then(stream => {
    video.srcObject = stream;
    video.onloadedmetadata = () => {
      video.play();
      initHandTracking(video);
    };
  });
