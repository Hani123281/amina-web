from flask import Flask, render_template_string

app = Flask(__name__)

HTML_CODE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Heart For You</title>
    <style>
        body {
            margin: 0;
            background-color: #050505;
            overflow: hidden;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            font-family: Consolas, monospace;
        }
        canvas {
            display: block;
        }
        .hint {
            position: fixed;
            bottom: 15px;
            color: rgba(255, 77, 109, 0.5);
            font-size: 13px;
            pointer-events: none;
        }
    </style>
</head>
<body>
    <canvas id="heartCanvas"></canvas>
    <div class="hint">اضغط على الشاشة لإعادة الرسم</div>

    <script>
        const canvas = document.getElementById("heartCanvas");
        const ctx = canvas.getContext("2d");

        let W, H, points = [], startTime;
        const TEXT = "LOVE YOU";
        const PINK = "255, 77, 109";

        function resize() {
            W = canvas.width = window.innerWidth;
            H = canvas.height = window.innerHeight;
            initPoints();
        }

        function initPoints() {
            points = [];
            const cx = W / 2;
            const cy = H / 2;
            const scale = Math.min(W, H) / 42;

            function makePoint(x, y, target) {
                return {
                    x: x,
                    y: y,
                    alpha: 0,
                    target: target,
                    delay: Math.random() * 7000
                };
            }

            for (let i = 0; i < 180; i++) {
                let t = (i / 180) * Math.PI * 2;
                let x = 16 * Math.pow(Math.sin(t), 3);
                let y = -(13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t));
                points.push(makePoint(cx + x * scale, cy + y * scale, 0.7 + Math.random() * 0.3));
            }

            for (let s of [0.2, 0.4, 0.6, 0.8]) {
                for (let i = 0; i < 80; i++) {
                    let t = (i / 80) * Math.PI * 2;
                    let x = 16 * Math.pow(Math.sin(t), 3);
                    let y = -(13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t));
                    points.push(makePoint(cx + x * scale * s, cy + y * scale * s, 0.3 + Math.random() * 0.4));
                }
            }

            startTime = performance.now();
        }

        function animate(now) {
            const elapsed = now - startTime;
            ctx.fillStyle = "#050505";
            ctx.fillRect(0, 0, W, H);

            const fontSize = Math.max(9, Math.min(W, H) / 60);
            ctx.font = `${fontSize}px Consolas, monospace`;
            ctx.textAlign = "center";
            ctx.textBaseline = "middle";

            for (let p of points) {
                if (elapsed > p.delay) {
                    p.alpha += (p.target - p.alpha) * 0.015;
                }
                if (p.alpha > 0.01) {
                    ctx.fillStyle = `rgba(${PINK}, ${p.alpha})`;
                    ctx.fillText(TEXT, p.x, p.y);
                }
            }

            requestAnimationFrame(animate);
        }

        window.addEventListener("resize", resize);
        window.addEventListener("click", initPoints);
        window.addEventListener("touchstart", initPoints);

        resize();
        requestAnimationFrame(animate);
    </script>
</body>
</html>
"""


@app.route("/")
def index():
  return render_template_string(HTML_CODE)


if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5000)
