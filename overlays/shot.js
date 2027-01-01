const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/modal.html');await p.screenshot({path:__dirname+'/free_site_modal.png'});
await p.addStyleTag({content:'body{background:transparent!important}'});
await p.screenshot({path:__dirname+'/free_site_modal_transparent.png',omitBackground:true});await b.close();})();
