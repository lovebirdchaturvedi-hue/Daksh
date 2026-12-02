/**
 * APD Global Trade — Luxury 3D Orbital Circle Globe Engine
 * Displays a premium whitish-gold circular globe with 85+ rotating countries
 * optimized for both Desktop and Mobile displays at 60fps.
 */

(function () {
    const COUNTRIES_85 = [
        { name: "India", flag: "🇮🇳", lat: 20.59, lon: 78.96, hub: true },
        { name: "UAE", flag: "🇦🇪", lat: 24.45, lon: 54.37, hub: true },
        { name: "USA", flag: "🇺🇸", lat: 37.09, lon: -95.71, hub: true },
        { name: "UK", flag: "🇬🇧", lat: 55.37, lon: -3.43, hub: true },
        { name: "Saudi Arabia", flag: "🇸🇦", lat: 23.88, lon: 45.07, hub: true },
        { name: "Germany", flag: "🇩🇪", lat: 51.16, lon: 10.45, hub: true },
        { name: "Singapore", flag: "🇸🇬", lat: 1.35, lon: 103.81, hub: true },
        { name: "China", flag: "🇨🇳", lat: 35.86, lon: 104.19 },
        { name: "Japan", flag: "🇯🇵", lat: 36.20, lon: 138.25 },
        { name: "Brazil", flag: "🇧🇷", lat: -14.23, lon: -51.92 },
        { name: "France", flag: "🇫🇷", lat: 46.22, lon: 2.21 },
        { name: "Italy", flag: "🇮🇹", lat: 41.87, lon: 12.56 },
        { name: "Spain", flag: "🇪🇸", lat: 40.46, lon: -3.74 },
        { name: "Netherlands", flag: "🇳🇱", lat: 52.13, lon: 5.29 },
        { name: "Australia", flag: "🇦🇺", lat: -25.27, lon: 133.77 },
        { name: "Canada", flag: "🇨🇦", lat: 56.13, lon: -106.34 },
        { name: "Qatar", flag: "🇶🇦", lat: 25.35, lon: 51.18 },
        { name: "Oman", flag: "🇴🇲", lat: 21.47, lon: 55.97 },
        { name: "Kuwait", flag: "🇰🇼", lat: 29.31, lon: 47.48 },
        { name: "Bahrain", flag: "🇧🇭", lat: 26.06, lon: 50.55 },
        { name: "Vietnam", flag: "🇻🇳", lat: 14.05, lon: 108.27 },
        { name: "Thailand", flag: "🇹🇭", lat: 15.87, lon: 100.99 },
        { name: "Malaysia", flag: "🇲🇾", lat: 4.21, lon: 101.97 },
        { name: "Indonesia", flag: "🇮🇩", lat: -0.78, lon: 113.92 },
        { name: "Philippines", flag: "🇵🇭", lat: 12.87, lon: 121.77 },
        { name: "South Korea", flag: "🇰🇷", lat: 35.90, lon: 127.76 },
        { name: "Turkey", flag: "🇹🇷", lat: 38.96, lon: 35.24 },
        { name: "Egypt", flag: "🇪🇬", lat: 26.82, lon: 30.80 },
        { name: "South Africa", flag: "🇿🇦", lat: -30.55, lon: 22.93 },
        { name: "Nigeria", flag: "🇳🇬", lat: 9.08, lon: 8.67 },
        { name: "Kenya", flag: "🇰🇪", lat: -0.02, lon: 37.90 },
        { name: "Tanzania", flag: "🇹🇿", lat: -6.36, lon: 34.88 },
        { name: "Ghana", flag: "🇬🇭", lat: 7.94, lon: -1.02 },
        { name: "Ethiopia", flag: "🇪🇹", lat: 9.14, lon: 40.48 },
        { name: "Morocco", flag: "🇲🇦", lat: 31.79, lon: -7.09 },
        { name: "Algeria", flag: "🇩🇿", lat: 28.03, lon: 1.65 },
        { name: "Togo", flag: "🇹🇬", lat: 8.61, lon: 0.82 },
        { name: "Benin", flag: "🇧🇯", lat: 9.30, lon: 2.31 },
        { name: "Ivory Coast", flag: "🇨🇮", lat: 7.53, lon: -5.54 },
        { name: "Senegal", flag: "🇸🇳", lat: 14.49, lon: -14.45 },
        { name: "Russia", flag: "🇷🇺", lat: 61.52, lon: 105.31 },
        { name: "Poland", flag: "🇵🇱", lat: 51.91, lon: 19.14 },
        { name: "Belgium", flag: "🇧🇪", lat: 50.50, lon: 4.46 },
        { name: "Switzerland", flag: "🇨🇭", lat: 46.81, lon: 8.22 },
        { name: "Sweden", flag: "🇸🇪", lat: 60.12, lon: 18.64 },
        { name: "Norway", flag: "🇳🇴", lat: 60.47, lon: 8.46 },
        { name: "Denmark", flag: "🇩🇰", lat: 56.26, lon: 9.50 },
        { name: "Austria", flag: "🇦🇹", lat: 47.51, lon: 14.55 },
        { name: "Portugal", flag: "🇵🇹", lat: 39.39, lon: -8.22 },
        { name: "Greece", flag: "🇬🇷", lat: 39.07, lon: 21.82 },
        { name: "Ireland", flag: "🇮🇪", lat: 53.14, lon: -7.69 },
        { name: "Finland", flag: "🇫🇮", lat: 61.92, lon: 25.74 },
        { name: "Mexico", flag: "🇲🇽", lat: 23.63, lon: -102.55 },
        { name: "Argentina", flag: "🇦🇷", lat: -38.41, lon: -63.61 },
        { name: "Chile", flag: "🇨🇱", lat: -35.67, lon: -71.54 },
        { name: "Colombia", flag: "🇨🇴", lat: 4.57, lon: -74.29 },
        { name: "Peru", flag: "🇵🇪", lat: -9.18, lon: -75.01 },
        { name: "Ecuador", flag: "🇪🇨", lat: -1.83, lon: -78.18 },
        { name: "New Zealand", flag: "🇳🇿", lat: -40.90, lon: 174.88 },
        { name: "Bangladesh", flag: "🇧🇩", lat: 23.68, lon: 90.35 },
        { name: "Sri Lanka", flag: "🇱🇰", lat: 7.87, lon: 80.77 },
        { name: "Nepal", flag: "🇳🇵", lat: 28.39, lon: 84.12 },
        { name: "Iraq", flag: "🇮🇶", lat: 33.22, lon: 43.67 },
        { name: "Jordan", flag: "🇯🇴", lat: 30.58, lon: 36.23 },
        { name: "Israel", flag: "🇮🇱", lat: 31.04, lon: 34.85 },
        { name: "Lebanon", flag: "🇱🇧", lat: 33.85, lon: 35.86 },
        { name: "Kazakhstan", flag: "🇰🇿", lat: 48.01, lon: 66.92 },
        { name: "Uzbekistan", flag: "🇺🇿", lat: 41.37, lon: 64.58 },
        { name: "Ukraine", flag: "🇺🇦", lat: 48.37, lon: 31.16 },
        { name: "Romania", flag: "🇷🇴", lat: 45.94, lon: 24.96 },
        { name: "Czechia", flag: "🇨🇿", lat: 49.81, lon: 15.47 },
        { name: "Hungary", flag: "🇭🇺", lat: 47.16, lon: 19.50 },
        { name: "Bulgaria", flag: "🇧🇬", lat: 42.73, lon: 25.48 },
        { name: "Croatia", flag: "🇭🇷", lat: 45.10, lon: 15.20 },
        { name: "Hong Kong", flag: "🇭🇰", lat: 22.31, lon: 114.16 },
        { name: "Taiwan", flag: "🇹🇼", lat: 23.69, lon: 120.96 },
        { name: "Myanmar", flag: "🇲🇲", lat: 21.91, lon: 95.95 },
        { name: "Cambodia", flag: "🇰🇭", lat: 12.56, lon: 104.99 },
        { name: "Sudan", flag: "🇸🇩", lat: 12.86, lon: 30.21 },
        { name: "Uganda", flag: "🇺🇬", lat: 1.37, lon: 32.29 },
        { name: "Rwanda", flag: "🇷🇼", lat: -1.94, lon: 29.87 },
        { name: "Mauritius", flag: "🇲🇺", lat: -20.34, lon: 57.55 },
        { name: "Maldives", flag: "🇲🇻", lat: 3.20, lon: 73.22 },
        { name: "Georgia", flag: "🇬🇪", lat: 42.31, lon: 43.35 },
        { name: "Norway", flag: "🇳🇴", lat: 60.47, lon: 8.46 },
        { name: "Panama", flag: "🇵🇦", lat: 8.53, lon: -80.78 }
    ];

    class LuxuryOrbitalGlobe {
        constructor(containerId) {
            this.container = document.getElementById(containerId);
            if (!this.container) return;

            // Ensure container itself cannot be pushed off-center by legacy CSS
            this.container.style.position = 'relative';
            this.container.style.left = '0px';
            this.container.style.right = '0px';
            this.container.style.marginLeft = 'auto';
            this.container.style.marginRight = 'auto';

            this.container.innerHTML = '';
            this.canvas = document.createElement('canvas');
            this.canvas.style.width = '100%';
            this.canvas.style.height = '100%';
            this.canvas.style.display = 'block';
            this.canvas.style.margin = '0 auto';
            this.canvas.style.cursor = 'grab';
            this.container.appendChild(this.canvas);
            this.ctx = this.canvas.getContext('2d');

            this.angleY = 0;
            this.angleX = 0.22;
            this.ringAngle = 0;
            this.isDragging = false;
            this.lastX = 0;
            this.lastY = 0;
            this.velX = 0.0032;
            this.arcPhase = 0;

            // Evenly distribute 85 countries on Fibonacci sphere + outer equatorial ring so names don't stack
            const n = COUNTRIES_85.length;
            const goldenAngle = Math.PI * (3 - Math.sqrt(5));
            this.nodes = COUNTRIES_85.map((c, i) => {
                const y = 1 - (i / (n - 1)) * 2;
                const radiusAtY = Math.sqrt(Math.max(0, 1 - y * y));
                const theta = goldenAngle * i;
                const radialMult = (i % 3 === 0) ? 1.15 : (i % 2 === 0 ? 1.05 : 0.96);
                return {
                    ...c,
                    x: Math.cos(theta) * radiusAtY * radialMult,
                    y: y * radialMult * 0.90,
                    z: Math.sin(theta) * radiusAtY * radialMult
                };
            });

            // Build sphere surface dots (clean golden dot-matrix globe)
            this.dots = [];
            const dotCount = 420;
            for (let i = 0; i < dotCount; i++) {
                const y = 1 - (i / (dotCount - 1)) * 2;
                const r = Math.sqrt(Math.max(0, 1 - y * y));
                const t = goldenAngle * i;
                this.dots.push({
                    x: Math.cos(t) * r,
                    y: y,
                    z: Math.sin(t) * r
                });
            }

            // Hub trade connections
            this.hubs = [
                { lat: 20.59, lon: 78.96 },   // India
                { lat: 24.45, lon: 54.37 },   // UAE
                { lat: 37.09, lon: -95.71 },  // USA
                { lat: 51.50, lon: -0.12 },   // UK
                { lat: 1.35, lon: 103.81 },   // Singapore
                { lat: 51.16, lon: 10.45 },   // Germany
                { lat: -14.23, lon: -51.92 }, // Brazil
                { lat: -25.27, lon: 133.77 }, // Australia
                { lat: 35.67, lon: 139.65 }   // Japan
            ];

            this.resize();
            window.addEventListener('resize', () => this.resize());
            this.bindControls();
            this.animate();
        }

        resize() {
            const rect = this.container.getBoundingClientRect();
            const dpr = Math.min(window.devicePixelRatio || 1, 2);
            const fallbackSize = window.innerWidth <= 768 ? 310 : 440;
            this.width = (rect.width && rect.width <= 600) ? rect.width : fallbackSize;
            this.height = (rect.height && rect.height <= 600) ? rect.height : fallbackSize;
            this.canvas.width = this.width * dpr;
            this.canvas.height = this.height * dpr;
            this.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
            this.cx = this.width / 2;
            this.cy = this.height / 2;
            const minDim = Math.min(this.width, this.height);
            this.radius = minDim * (window.innerWidth <= 768 ? 0.30 : 0.33);
        }

        bindControls() {
            const onStart = (x, y) => {
                this.isDragging = true;
                this.lastX = x;
                this.lastY = y;
                this.canvas.style.cursor = 'grabbing';
            };
            const onMove = (x, y) => {
                if (!this.isDragging) return;
                const dx = x - this.lastX;
                const dy = y - this.lastY;
                this.angleY += dx * 0.008;
                this.angleX = Math.max(-0.7, Math.min(0.7, this.angleX + dy * 0.005));
                this.lastX = x;
                this.lastY = y;
            };
            const onEnd = () => {
                this.isDragging = false;
                this.canvas.style.cursor = 'grab';
            };

            this.canvas.addEventListener('mousedown', e => onStart(e.clientX, e.clientY));
            window.addEventListener('mousemove', e => onMove(e.clientX, e.clientY));
            window.addEventListener('mouseup', onEnd);

            this.canvas.addEventListener('touchstart', e => {
                if (e.touches.length === 1) onStart(e.touches[0].clientX, e.touches[0].clientY);
            }, { passive: true });
            this.canvas.addEventListener('touchmove', e => {
                if (e.touches.length === 1) onMove(e.touches[0].clientX, e.touches[0].clientY);
            }, { passive: true });
            window.addEventListener('touchend', onEnd);
        }

        project(x, y, z) {
            // Rotate Y
            const cosY = Math.cos(this.angleY);
            const sinY = Math.sin(this.angleY);
            const x1 = x * cosY - z * sinY;
            const z1 = z * cosY + x * sinY;

            // Rotate X
            const cosX = Math.cos(this.angleX);
            const sinX = Math.sin(this.angleX);
            const y2 = y * cosX - z1 * sinX;
            const z2 = z1 * cosX + y * sinX;

            const fov = 3.6;
            const scale = fov / (fov - z2 * 0.9);
            return {
                sx: this.cx + x1 * this.radius * scale,
                sy: this.cy + y2 * this.radius * scale,
                z: z2,
                scale: scale
            };
        }

        latLonToUnit(lat, lon) {
            const phi = (90 - lat) * (Math.PI / 180);
            const theta = (lon + 180) * (Math.PI / 180);
            return {
                x: -Math.sin(phi) * Math.cos(theta),
                y: -Math.cos(phi),
                z: Math.sin(phi) * Math.sin(theta)
            };
        }

        animate() {
            requestAnimationFrame(() => this.animate());
            if (!this.isDragging) {
                this.angleY += this.velX;
            }
            this.ringAngle += 0.008;
            this.arcPhase += 0.025;
            this.draw();
        }

        draw() {
            const ctx = this.ctx;
            const r = this.radius;
            const cx = this.cx;
            const cy = this.cy;
            const isMobile = window.innerWidth <= 768;

            ctx.clearRect(0, 0, this.width, this.height);

            // 1. Soft champagne golden aura glow behind circle
            const aura = ctx.createRadialGradient(cx, cy, r * 0.5, cx, cy, r * 1.48);
            aura.addColorStop(0, 'rgba(212, 175, 55, 0.18)');
            aura.addColorStop(0.65, 'rgba(250, 204, 21, 0.07)');
            aura.addColorStop(1, 'rgba(255, 255, 255, 0)');
            ctx.fillStyle = aura;
            ctx.beginPath();
            ctx.arc(cx, cy, r * 1.48, 0, Math.PI * 2);
            ctx.fill();

            // 2. Outer rotating golden circular halo rings
            ctx.save();
            ctx.strokeStyle = 'rgba(180, 134, 11, 0.35)';
            ctx.lineWidth = 1.4;
            ctx.setLineDash([8, 6]);
            ctx.beginPath();
            ctx.arc(cx, cy, r * 1.24, this.ringAngle, this.ringAngle + Math.PI * 2);
            ctx.stroke();

            ctx.strokeStyle = 'rgba(212, 175, 55, 0.25)';
            ctx.lineWidth = 1;
            ctx.setLineDash([4, 8]);
            ctx.beginPath();
            ctx.arc(cx, cy, r * 1.38, -this.ringAngle * 0.7, -this.ringAngle * 0.7 + Math.PI * 2);
            ctx.stroke();
            ctx.setLineDash([]);
            ctx.restore();

            // 3. Pearlescent Ivory-White 3D Circle Sphere
            const sphereGrad = ctx.createRadialGradient(cx - r * 0.3, cy - r * 0.3, r * 0.1, cx, cy, r);
            sphereGrad.addColorStop(0, '#ffffff');
            sphereGrad.addColorStop(0.55, '#fdfaf0');
            sphereGrad.addColorStop(0.85, '#f6ebd0');
            sphereGrad.addColorStop(1, '#e7d29d');

            ctx.save();
            ctx.shadowColor = 'rgba(180, 134, 11, 0.28)';
            ctx.shadowBlur = 32;
            ctx.fillStyle = sphereGrad;
            ctx.beginPath();
            ctx.arc(cx, cy, r, 0, Math.PI * 2);
            ctx.fill();
            ctx.restore();

            // Crisp golden border around the globe circle
            ctx.strokeStyle = 'rgba(212, 175, 55, 0.75)';
            ctx.lineWidth = 2;
            ctx.beginPath();
            ctx.arc(cx, cy, r, 0, Math.PI * 2);
            ctx.stroke();

            // 4. Back-half nodes (z < 0) drawn softly behind front features
            const projectedNodes = this.nodes.map(node => {
                const p = this.project(node.x, node.y, node.z);
                return { node, ...p };
            }).sort((a, b) => a.z - b.z);

            projectedNodes.forEach(item => {
                if (item.z < 0) {
                    this.drawCountryLabel(ctx, item, isMobile, true);
                }
            });

            // 5. Globe Longitude/Latitude Graticules & Matrix Dots
            ctx.save();
            ctx.beginPath();
            ctx.arc(cx, cy, r, 0, Math.PI * 2);
            ctx.clip();

            // Dot matrix
            this.dots.forEach(d => {
                const p = this.project(d.x, d.y, d.z);
                if (p.z > -0.1) {
                    const alpha = Math.max(0.08, (p.z + 0.1) * 0.45);
                    ctx.fillStyle = `rgba(180, 134, 11, ${alpha.toFixed(2)})`;
                    ctx.beginPath();
                    ctx.arc(p.sx, p.sy, isMobile ? 1.1 : 1.4, 0, Math.PI * 2);
                    ctx.fill();
                }
            });

            // Meridian wireframe rings
            for (let m = 0; m < 6; m++) {
                const rot = (m * Math.PI) / 6;
                ctx.beginPath();
                let started = false;
                for (let a = 0; a <= Math.PI * 2 + 0.1; a += 0.15) {
                    const p = this.project(Math.sin(a) * Math.cos(rot), Math.cos(a), Math.sin(a) * Math.sin(rot));
                    if (p.z > -0.15) {
                        if (!started) { ctx.moveTo(p.sx, p.sy); started = true; }
                        else ctx.lineTo(p.sx, p.sy);
                    } else {
                        started = false;
                    }
                }
                ctx.strokeStyle = 'rgba(212, 175, 55, 0.28)';
                ctx.lineWidth = 0.9;
                ctx.stroke();
            }

            // Equator & Tropics parallels
            [-0.45, 0, 0.45].forEach(latY => {
                const rr = Math.sqrt(1 - latY * latY);
                ctx.beginPath();
                let started = false;
                for (let a = 0; a <= Math.PI * 2 + 0.1; a += 0.15) {
                    const p = this.project(Math.cos(a) * rr, latY, Math.sin(a) * rr);
                    if (p.z > -0.15) {
                        if (!started) { ctx.moveTo(p.sx, p.sy); started = true; }
                        else ctx.lineTo(p.sx, p.sy);
                    } else {
                        started = false;
                    }
                }
                ctx.strokeStyle = latY === 0 ? 'rgba(180, 134, 11, 0.45)' : 'rgba(212, 175, 55, 0.22)';
                ctx.lineWidth = latY === 0 ? 1.2 : 0.8;
                ctx.stroke();
            });

            // Glowing trade corridor arcs between India hub & world hubs
            const indiaU = this.latLonToUnit(this.hubs[0].lat, this.hubs[0].lon);
            const pIndia = this.project(indiaU.x, indiaU.y, indiaU.z);
            this.hubs.slice(1).forEach((h, idx) => {
                const u = this.latLonToUnit(h.lat, h.lon);
                const pEnd = this.project(u.x, u.y, u.z);
                if (pIndia.z > -0.2 || pEnd.z > -0.2) {
                    const mx = (pIndia.sx + pEnd.sx) / 2;
                    const my = (pIndia.sy + pEnd.sy) / 2 - r * 0.25;
                    ctx.beginPath();
                    ctx.moveTo(pIndia.sx, pIndia.sy);
                    ctx.quadraticCurveTo(mx, my, pEnd.sx, pEnd.sy);
                    ctx.strokeStyle = 'rgba(180, 134, 11, 0.42)';
                    ctx.lineWidth = 1.4;
                    ctx.stroke();

                    // Moving golden pulse dot along trade arc
                    const t = (this.arcPhase + idx * 0.22) % 1;
                    const qx = (1 - t) * (1 - t) * pIndia.sx + 2 * (1 - t) * t * mx + t * t * pEnd.sx;
                    const qy = (1 - t) * (1 - t) * pIndia.sy + 2 * (1 - t) * t * my + t * t * pEnd.sy;
                    ctx.fillStyle = '#b45309';
                    ctx.beginPath();
                    ctx.arc(qx, qy, 2.5, 0, Math.PI * 2);
                    ctx.fill();
                }
            });

            ctx.restore();

            // 6. Front-half country labels (z >= 0) sorted back-to-front for crisp legibility
            projectedNodes.forEach(item => {
                if (item.z >= 0) {
                    this.drawCountryLabel(ctx, item, isMobile, false);
                }
            });
        }

        drawCountryLabel(ctx, item, isMobile, isBack) {
            const { node, sx, sy, z } = item;
            const depthRatio = (z + 1.2) / 2.4; // ~0.0 to ~1.0
            const alpha = isBack ? Math.max(0.16, depthRatio * 0.4) : Math.min(1, 0.55 + z * 0.5);
            const baseFont = isMobile ? 8.5 : 10.5;
            const fontSize = Math.max(7.5, baseFont * (0.78 + depthRatio * 0.35));

            ctx.save();
            ctx.globalAlpha = alpha;
            ctx.font = `${node.hub ? '800' : '600'} ${fontSize.toFixed(1)}px "Plus Jakarta Sans", "Inter", sans-serif`;
            const label = `${node.flag} ${node.name}`;
            const textW = ctx.measureText(label).width;
            const padX = isMobile ? 5 : 7;
            const padY = isMobile ? 2.5 : 3.5;
            const pillW = textW + padX * 2;
            const pillH = fontSize + padY * 2;

            // Only draw pill badge for front-facing nodes so mobile stays clean & airy
            if (!isBack) {
                ctx.fillStyle = node.hub ? 'rgba(255, 250, 230, 0.96)' : 'rgba(255, 255, 255, 0.90)';
                ctx.strokeStyle = node.hub ? 'rgba(180, 134, 11, 0.85)' : 'rgba(212, 175, 55, 0.45)';
                ctx.lineWidth = node.hub ? 1.2 : 0.8;
                ctx.beginPath();
                if (ctx.roundRect) {
                    ctx.roundRect(sx - pillW / 2, sy - pillH / 2, pillW, pillH, 999);
                } else {
                    ctx.rect(sx - pillW / 2, sy - pillH / 2, pillW, pillH);
                }
                ctx.fill();
                ctx.stroke();
            }

            ctx.fillStyle = isBack ? '#a16207' : (node.hub ? '#78350f' : '#78350f');
            ctx.textAlign = 'center';
            ctx.textBaseline = 'middle';
            ctx.fillText(label, sx, sy + 0.5);
            ctx.restore();
        }
    }

    document.addEventListener('DOMContentLoaded', () => {
        if (document.getElementById('globe-container')) {
            new LuxuryOrbitalGlobe('globe-container');
        }
    });
})();
