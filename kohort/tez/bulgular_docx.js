const fs=require('fs');const d=require('docx');
const {Document,Packer,Paragraph,TextRun,Table,TableRow,TableCell,WidthType,AlignmentType,ImageRun,HeadingLevel,BorderStyle,ShadingType,PageNumber,Footer}=d;
const K=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const SD=process.argv[3];
const CM=567, TW=Math.round((21-4-2.5)*CM); // metin genisligi dxa
const F='Times New Roman';
const run=(t,o={})=>new TextRun({text:t,font:F,size:o.size||24,bold:o.bold});
const ch=[];
for(const b of K){
 if(b.t==='h'){ch.push(new Paragraph({heading:b.l===1?HeadingLevel.HEADING_1:(b.l===2?HeadingLevel.HEADING_2:HeadingLevel.HEADING_3),spacing:{before:240,after:120,line:360},alignment:b.l===1?AlignmentType.CENTER:AlignmentType.LEFT,children:[run(b.x,{bold:true})]}));}
 else if(b.t==='p'){ch.push(new Paragraph({alignment:AlignmentType.JUSTIFIED,indent:{firstLine:Math.round(1.25*CM)},spacing:{line:360,after:0},children:[run(b.x)]}));}
 else if(b.t==='tablo'){
  ch.push(new Paragraph({spacing:{before:240,after:60,line:240},keepNext:true,children:[run(b.baslik,{size:20})]}));
  const n=b.bas.length; const w0=Math.round(TW*(n>6?0.24:0.30)); const wr=Math.floor((TW-w0)/(n-1)); let cw=[w0,...Array(n-1).fill(wr)]; if(b.oran){const t=b.oran.reduce((a,c)=>a+c,0); cw=b.oran.map(r=>Math.floor(TW*r/t)); cw[0]+=TW-cw.reduce((a,c)=>a+c,0);}
  const bd={style:BorderStyle.SINGLE,size:4,color:'000000'}, no={style:BorderStyle.NONE,size:0,color:'FFFFFF'};
  const cell=(t,i,h,last)=>new TableCell({width:{size:cw[i],type:WidthType.DXA},margins:{top:30,bottom:30,left:60,right:60},
     borders:{top:h?bd:no,bottom:(h||last)?bd:no,left:no,right:no},
     children:[new Paragraph({alignment:i===0?AlignmentType.LEFT:AlignmentType.CENTER,spacing:{line:240},children:[run(String(t),{size:n>7?16:18,bold:h})]})]});
  const rows=[new TableRow({tableHeader:true,children:b.bas.map((t,i)=>cell(t,i,true,false))})];
  b.sat.forEach((r,j)=>rows.push(new TableRow({children:r.map((t,i)=>cell(t,i,false,j===b.sat.length-1))})));
  ch.push(new Table({width:{size:TW,type:WidthType.DXA},columnWidths:cw,rows}));
  if(b.not) ch.push(new Paragraph({spacing:{before:40,after:240,line:240},children:[run(b.not,{size:18})]}));
 }
 else if(b.t==='sekil'){
  const p=SD+'/'+b.dosya; const buf=fs.readFileSync(p); const W=buf.readUInt32BE(16),H=buf.readUInt32BE(20);
  let wcm=b.gen; let hcm=wcm*H/W; if(hcm>17){hcm=17;wcm=hcm*W/H;}
  const px=c=>Math.round(c/2.54*96);
  ch.push(new Paragraph({alignment:AlignmentType.CENTER,spacing:{before:240},keepNext:true,children:[new ImageRun({type:'png',data:buf,transformation:{width:px(wcm),height:px(hcm)}})]}));
  ch.push(new Paragraph({spacing:{before:60,after:240,line:240},alignment:AlignmentType.JUSTIFIED,children:[run(b.alt,{size:20})]}));
 }
}
const doc=new Document({styles:{default:{document:{run:{font:F,size:24}}},paragraphStyles:[
 {id:'Heading1',name:'Heading 1',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:F,size:24,bold:true},paragraph:{outlineLevel:0}},
 {id:'Heading2',name:'Heading 2',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:F,size:24,bold:true},paragraph:{outlineLevel:1}},
 {id:'Heading3',name:'Heading 3',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:F,size:24,bold:true},paragraph:{outlineLevel:2}}]},
 sections:[{properties:{page:{size:{width:11906,height:16838},margin:{left:Math.round(4*CM),right:Math.round(2.5*CM),top:3*CM,bottom:3*CM}}},
  footers:{default:new Footer({children:[new Paragraph({alignment:AlignmentType.CENTER,children:[new TextRun({children:[PageNumber.CURRENT],font:F,size:24})]})]})},
  children:ch}]});
Packer.toBuffer(doc).then(b=>{fs.writeFileSync(process.argv[4],b);console.log('ok',process.argv[4]);});
