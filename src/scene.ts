import Phaser from 'phaser';
import type { World } from './model.js';
import hero from '../assets/hero.png';
import ghoul from '../assets/ghoul.png';
import bat from '../assets/bat.png';
import knight from '../assets/knight.png';
import gem from '../assets/gem.png';
import bolt from '../assets/bolt.png';
import ground from '../assets/ground.png';
const atlas = {hero,ghoul,bat,knight,gem,bolt};
export class WatchScene extends Phaser.Scene {
 private views = new Map<object, Phaser.GameObjects.Sprite>();
 private hero!: Phaser.GameObjects.Sprite;
 private trail!: Phaser.GameObjects.Sprite;
 private fx!: Phaser.GameObjects.Graphics;
 constructor(private world:()=>World,private tick:(dt:number)=>void){super('watch')}
 preload(){for(const [key,url] of Object.entries(atlas))this.load.spritesheet(key,url,{frameWidth:16,frameHeight:16});this.load.image('ground',ground)}
 create(){this.add.tileSprite(480,270,960,540,'ground').setDepth(-100);this.fx=this.add.graphics().setDepth(2000);this.hero=this.add.sprite(480,270,'hero').setDisplaySize(44,44);this.trail=this.add.sprite(480,270,'hero').setDisplaySize(44,44).setAlpha(.3);this.game.canvas.dataset.ready='true';this.events.once('shutdown',()=>this.views.clear())}
 private view(obj:object,key:string,x:number,y:number,size:number,frame:number){let s=this.views.get(obj);if(!s){s=this.add.sprite(x,y,key,frame);this.views.set(obj,s)}return s.setPosition(x,y).setFrame(frame).setDisplaySize(size,size)}
 update(_time:number,delta:number){this.tick(Math.min(delta/1000,.05));const w=this.world(),f=Math.floor(w.time*8)%4,live=new Set<object>();this.fx.clear();this.fx.lineStyle(3,0x465650).strokeRect(5,5,950,530);
 for(const g of w.gems){live.add(g);this.view(g,'gem',g.x,g.y,18,f).setDepth(0)}
 if(w.aura)this.fx.lineStyle(2,0x65caba,.4).strokeCircle(w.x,w.y,65+w.aura*12);
 for(const e of w.enemies){live.add(e);const s=this.view(e,e.kind,e.x,e.y,e.boss?76:38,f).setDepth(10+e.y).setFlipX(e.x>w.x);if(e.hit>0)s.setTintFill(0xffe6ca);else s.clearTint();if(e.boss){this.fx.fillStyle(0x201622).fillRect(e.x-34,e.y-44,68,5);this.fx.fillStyle(0xe56870).fillRect(e.x-34,e.y-44,68*Math.max(0,e.hp/e.max),5)}}
 for(const b of w.bolts){live.add(b);this.view(b,'bolt',b.x,b.y,24,0).setDepth(1000).setRotation(Math.atan2(b.vy,b.vx)+Math.PI/4)}
 for(const [obj,s] of this.views)if(!live.has(obj)){s.destroy();this.views.delete(obj)}
 this.hero.setPosition(w.x,w.y).setDepth(10+w.y).setFrame(f).setFlipX(w.face<0).setVisible(w.hurt===0||Math.floor(w.time*18)%2===0);
 this.trail.setPosition(w.x-w.dx*23,w.y-w.dy*23).setDepth(9+w.y).setFrame(f).setFlipX(w.face<0).setVisible(w.dashTime>0);
 this.game.canvas.dataset.playerX=String(w.x);this.game.canvas.dataset.playerY=String(w.y);
 }
}
