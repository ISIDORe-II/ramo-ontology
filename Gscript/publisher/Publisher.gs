// Standalone, maintainer-only Apps Script web app. Never install this file in the shared Sheet.
const API_='https://api.github.com/repos/ISIDORe-II/ramo-ontology';
const FILE_='sync/request.json';
function doGet() {
  return HtmlService.createHtmlOutput('<h2>RAMO staging</h2><form onsubmit="submitSync(event)"><label>What changed?<br><textarea id="reason" required maxlength="500"></textarea></label><p><button id="submit">Sync to staging</button></p></form><pre id="result"></pre><script>function submitSync(e){e.preventDefault();submitButton(true);google.script.run.withSuccessHandler(show).withFailureHandler(x=>show(x.message)).queueStaging(document.getElementById("reason").value)}function submitButton(b){document.getElementById("submit").disabled=b}function show(x){document.getElementById("result").textContent=x;submitButton(false)}</script>');
}
function api_(path,method,body) {
  const pat=PropertiesService.getScriptProperties().getProperty('RAMO_GITHUB_TOKEN');
  if(!pat)throw Error('Missing private publisher configuration.');
  const opts={method:method||'get',headers:{Authorization:'Bearer '+pat,Accept:'application/vnd.github+json'},muteHttpExceptions:true};
  if(body){opts.contentType='application/json';opts.payload=JSON.stringify(body);}
  const resp=UrlFetchApp.fetch(API_+path,opts), code=resp.getResponseCode();
  if(code===404 && !method)return null;
  if(code<200||code>=300)throw Error('GitHub request failed ('+code+').');
  return JSON.parse(resp.getContentText());
}
function revision_(id) {
  let pageToken,latest;
  do {const p=Drive.Revisions.list(id,{fields:'nextPageToken,revisions(id)',pageSize:1000,pageToken:pageToken});(p.revisions||[]).forEach(r=>latest=String(r.id));pageToken=p.nextPageToken;}while(pageToken);
  if(!latest||!/^\d+$/.test(latest))throw Error('No numeric Drive revision returned; nothing queued.');
  return latest;
}
function fingerprint_(b){
  const indices=Array.from({length:21},(_,i)=>15+i);
  const defs=[['Schema',[3,4,9,11],0],['Prefixes',[1,2],1],['CompleteList',[0,1,2,3,4,5,6,7,13,14,...indices,41],0],['EnumeratedValues',[0,1,2,3,4],0]];
  const data=defs.map(([name,cols,gate])=>{let rows=b.getSheetByName(name).getDataRange().getValues().slice(2);if(name==='Schema')rows=rows.slice(0,1);return [name,rows.filter(r=>r[gate]!=='' && r[gate]!=null).map(r=>cols.map(i=>String(r[i]??'')))];});
  return Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256,JSON.stringify(data),Utilities.Charset.UTF_8).map(n=>('0'+((n+256)%256).toString(16)).slice(-2)).join('');
}
function queueStaging(note) {
  const props=PropertiesService.getScriptProperties();
  // Never rely on the secrecy of a web-app URL. Deploy as "only myself".
  const effective=Session.getEffectiveUser().getEmail(), active=Session.getActiveUser().getEmail();
  if(!active||active!==effective||active!==props.getProperty('RAMO_MAINTAINER_EMAIL'))throw Error('Maintainer access required.');
  note=String(note||'').trim();if(!note||note.length>500||/^[=+@-]/.test(note))throw Error('Supply a short plain-text change note.');
  const id=props.getProperty('RAMO_SHEET_ID'),b=SpreadsheetApp.openById(id);
  if(b.getSheetByName('Schema').getRange('C3').getValue()!=='https://w3id.org/ramo/')throw Error('Not the RAMO authoring Sheet.');
  const lock=LockService.getScriptLock();lock.waitLock(10000);
  try{
    const log=b.getSheetByName('Log');if(!log)throw Error('The native Log tab is missing.');
    const revision=revision_(id);const activeRequest=api_('/contents/'+FILE_+'?ref=staging');
    const seen=activeRequest && JSON.parse(Utilities.newBlob(Utilities.base64Decode(activeRequest.content)).getDataAsString());
    if(seen && seen.public_input_sha256===fingerprint_(b))throw Error('These inputs have already been queued. Re-run the existing workflow to retry.');
    const row=log.getLastRow()+1;log.getRange(row,1,1,5).setValues([[new Date(),'Staging',revision,note,'Preparing']]);
    SpreadsheetApp.flush();
    try{
      const data={sheet_revision:revision,public_input_sha256:fingerprint_(b),schema_version:b.getSheetByName('Schema').getRange('J3').getDisplayValue()};
      if(!/^\d+\.\d+\.\d+$/.test(data.schema_version))throw Error('Schema.J3 is not a three-part model version.');
      const content=Utilities.base64Encode(JSON.stringify(data,null,2)+'\n',Utilities.Charset.UTF_8);
      const req={branch:'staging',message:'Request RAMO staging build for source revision '+revision,content};if(activeRequest)req.sha=activeRequest.sha;
      const reply=api_('/contents/'+FILE_,'put',req);
      log.getRange(row,5,1,2).setValues([['Queued',reply.commit.html_url]]);
      return 'Queued on staging: '+reply.commit.html_url+' . Check GitHub Actions for the build result.';
    }catch(err){log.getRange(row,5).setValue('Queue failed');throw err;}
  }finally{lock.releaseLock();}
}
