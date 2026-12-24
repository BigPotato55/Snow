import Cairo from 'cairo';
import GLib from 'gi://GLib';
import St from 'gi://St';

import {Extension} from 'resource:///org/gnome/shell/extensions/extension.js';
import * as Main from 'resource:///org/gnome/shell/ui/main.js';
import {SnowScene} from './scene.js';

export default class SnowExtension extends Extension {
    enable() {
        this._sprites = {};
        for (const name of ['tree', 'sleigh', 'red', 'green', 'blue']) {
            const path = this.dir.get_child('assets').get_child(`${name}.png`).get_path();
            this._sprites[name] = Cairo.ImageSurface.createFromPNG(path);
        }
        const monitor = Main.layoutManager.primaryMonitor;
        if (!monitor)
            return;

        this._scene = new SnowScene(monitor.width, monitor.height);
        this._area = new St.DrawingArea({reactive: false, can_focus: false});
        this._area.connect('repaint', area => this._draw(area));
        this._place();
        Main.layoutManager.addTopChrome(this._area, {
            affectsInputRegion: false,
            affectsStruts: false,
            trackFullscreen: false,
        });
        this._signals = [
            [Main.layoutManager, Main.layoutManager.connect('monitors-changed', () => this._place())],
            [Main.overview, Main.overview.connect('showing', () => this._area.hide())],
            [Main.overview, Main.overview.connect('hidden', () => this._area.show())],
        ];
        if (Main.overview.visible)
            this._area.hide();
        this._last = GLib.get_monotonic_time();
        this._timer = GLib.timeout_add(GLib.PRIORITY_DEFAULT, 33, () => {
            const now = GLib.get_monotonic_time();
            if (this._area.visible) {
                this._scene.advance((now - this._last) / 1000000);
                this._area.queue_repaint();
            }
            this._last = now;
            return GLib.SOURCE_CONTINUE;
        });
    }

    _place() {
        const monitor = Main.layoutManager.primaryMonitor;
        if (!monitor || !this._area)
            return;
        this._area.set_position(monitor.x, monitor.y);
        this._area.set_size(monitor.width, monitor.height);
        this._scene.resize(monitor.width, monitor.height);
    }

    _sprite(cr, name, x, y, width, height, nativeWidth) {
        cr.save();
        cr.translate(x, y);
        cr.scale(width / nativeWidth, height / (name === 'sleigh' ? 200 : nativeWidth));
        cr.setSourceSurface(this._sprites[name], 0, 0);
        cr.paint();
        cr.restore();
    }

    _draw(area) {
        if (!this._scene)
            return;
        const cr = area.get_context();
        try {
            cr.setOperator(Cairo.Operator.CLEAR);
            cr.paint();
            cr.setOperator(Cairo.Operator.OVER);
            for (const ornament of this._scene.ornaments) {
                const name = ['red', 'green', 'blue'][ornament.color];
                this._sprite(cr, name, ornament.x - ornament.size / 2, ornament.y,
                    ornament.size, ornament.size, 100);
            }
            for (const tree of this._scene.trees)
                this._sprite(cr, 'tree', tree.x - tree.size / 2, tree.y - tree.size,
                    tree.size, tree.size, 500);
            const sleigh = this._scene.sleigh;
            if (sleigh)
                this._sprite(cr, 'sleigh', sleigh.x, sleigh.y + Math.sin(sleigh.elapsed * 3) * 7,
                    sleigh.width, sleigh.width / 3, 600);
            cr.setSourceRGBA(1, 1, 1, 0.8);
            for (const flake of this._scene.flakes) {
                cr.newSubPath();
                cr.arc(flake.x, flake.y, flake.radius, 0, 2 * Math.PI);
            }
            cr.fill();
        } finally {
            cr.$dispose();
        }
    }

    disable() {
        if (this._timer) {
            GLib.Source.remove(this._timer);
            this._timer = 0;
        }
        for (const [object, id] of this._signals ?? [])
            object.disconnect(id);
        this._signals = [];
        if (this._area) {
            Main.layoutManager.removeChrome(this._area);
            this._area.destroy();
        }
        this._area = null;
        this._scene = null;
        this._sprites = null;
    }
}
