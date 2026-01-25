export const gestureState = {
  pinch: 0,
  palmOpen: false
};

export async function initHandTracking(video) {
  const hands = new Hands({
    locateFile: file =>
      `https://cdn.jsdelivr.net/npm/@mediapipe/hands/${file}`
  });

  hands.setOptions({
    maxNumHands: 1,
    modelComplexity: 1,
    minDetectionConfidence: 0.6,
    minTrackingConfidence: 0.6
  });

  hands.onResults(results => {
    if (!results.multiHandLandmarks || results.multiHandLandmarks.length === 0) {
      gestureState.pinch = 0;
      gestureState.palmOpen = false;
      return;
    }

    const lm = results.multiHandLandmarks[0];

    const thumb = lm[4];
    const index = lm[8];

    const pinchDist = Math.hypot(
      thumb.x - index.x,
      thumb.y - index.y
    );

    gestureState.pinch = Math.max(0, Math.min(1, 1 - pinchDist * 5));
    gestureState.palmOpen = pinchDist > 0.15;
  });

  async function loop() {
    await hands.send({ image: video });
    requestAnimationFrame(loop);
  }

  loop();
}
