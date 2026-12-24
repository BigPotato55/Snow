// Animation state in logical desktop pixels.
export class SnowScene {
    constructor(width, height, random = Math.random) {
        this.width = Math.max(1, width);
        this.height = Math.max(1, height);
        this.random = random;
        this.range = (a, b) => a + random() * (b - a);
        this.flakes = Array.from({length: 100}, () => ({
            x: this.range(0, this.width), y: this.range(-this.height, this.height),
            radius: this.range(2, 5), speed: this.range(60, 180),
            phase: this.range(0, 100),
        }));
        this.trees = Array.from({length: 5}, () => ({
            x: this.range(0, this.width), y: Math.max(0, this.height - this.range(50, 200)),
            size: this.range(150, 350),
        }));
        this.ornaments = [];
        this.sleigh = null;
        this.wait = 8;
    }

    resize(width, height) {
        width = Math.max(1, width);
        height = Math.max(1, height);
        for (const item of [...this.flakes, ...this.trees, ...this.ornaments]) {
            item.x *= width / this.width;
            item.y *= height / this.height;
        }
        if (this.sleigh) {
            this.sleigh.x *= width / this.width;
            this.sleigh.y *= height / this.height;
        }
        this.width = width;
        this.height = height;
    }

    advance(seconds) {
        const dt = Math.min(0.1, Math.max(0, seconds));
        if (!dt)
            return;
        for (const flake of this.flakes) {
            flake.y += flake.speed * dt;
            flake.x = (flake.x + Math.sin(flake.y / 50 + flake.phase) * 30 * dt + this.width) % this.width;
            if (flake.y > this.height + flake.radius) {
                flake.y = -this.range(5, 50);
                flake.x = this.range(0, this.width);
            }
        }
        if (!this.sleigh) {
            this.wait -= dt;
            if (this.wait <= 0) {
                const width = Math.min(480, Math.max(180, this.width * 0.30));
                this.sleigh = {x: -width, y: this.height * this.range(0.12, 0.32),
                    width, speed: Math.max(140, this.width / 7), elapsed: 0};
            }
        } else {
            this.sleigh.x += this.sleigh.speed * dt;
            this.sleigh.elapsed += dt;
            if (this.sleigh.x > this.width) {
                this.sleigh = null;
                this.wait = this.range(25, 55);
            }
        }
        if (this.ornaments.length < 4 && this.random() < 1 - Math.exp(-0.3 * dt)) {
            this.ornaments.push({x: this.range(0, this.width), y: -50,
                speed: this.range(180, 360), size: this.range(50, 100),
                color: Math.floor(this.random() * 3)});
        }
        for (const ornament of this.ornaments)
            ornament.y += ornament.speed * dt;
        this.ornaments = this.ornaments.filter(o => o.y < this.height);
    }
}
