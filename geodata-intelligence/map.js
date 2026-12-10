// Draw an illustrative terrain, independent of any client dataset.
const map = document.querySelector('.map');
const context = map.getContext('2d');

if (context) {
  const { width, height } = map;
  context.strokeStyle = '#dcd9d2';
  context.lineWidth = 1;
  for (let x = 20; x < width; x += 24) {
    context.beginPath();
    context.moveTo(x, 0);
    context.lineTo(x, height);
    context.stroke();
  }
  for (let y = 20; y < height; y += 24) {
    context.beginPath();
    context.moveTo(0, y);
    context.lineTo(width, y);
    context.stroke();
  }

  for (let ring = 1; ring <= 19; ring++) {
    context.strokeStyle = ring % 5 === 0 ? '#5f5e59' : '#a19d94';
    context.lineWidth = ring % 5 === 0 ? 1.8 : 1.15;
    context.beginPath();
    for (let step = 0; step <= 180; step++) {
      const angle = step * Math.PI / 90;
      const shape = 1 + .21 * Math.sin(3 * angle + ring / 11)
        + .09 * Math.cos(5 * angle - ring / 9);
      const x = width * .51 + Math.cos(angle) * ring * 13 * shape;
      const y = height * .48 + Math.sin(angle) * ring * 9 * shape + (x - width / 2) * .17;
      if (step === 0) context.moveTo(x, y);
      else context.lineTo(x, y);
    }
    context.closePath();
    context.stroke();
  }

  for (const [x, y] of [[150, 128], [270, 183], [364, 262]]) {
    context.fillStyle = '#edebe6';
    context.strokeStyle = '#32322f';
    context.lineWidth = 2;
    context.beginPath();
    context.arc(x, y, 7, 0, Math.PI * 2);
    context.fill();
    context.stroke();
  }
}
