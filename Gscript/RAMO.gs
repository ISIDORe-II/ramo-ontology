// Install in the RAMO COPY only, replacing the copied EVORAO menu and its handlers.
// No token is stored here. The private publisher records the note and queues staging.
const REPO_ = 'https://github.com/ISIDORe-II/ramo-ontology';
function sheet_() {
  const b=SpreadsheetApp.getActive();
  if (!b || !b.getSheetByName('Schema') || b.getSheetByName('Schema').getRange('C3').getValue()!=='https://w3id.org/ramo/') throw Error('Not the RAMO authoring Sheet.');
  return b;
}
function onOpen() {
  sheet_();SpreadsheetApp.getUi().createMenu('RAMO').addItem('Apply reviewed alpha fields','applyRamoAlpha').addItem('Update resource wording and external terms','updateExternalTerms').addItem('Sync to staging','openRamoStaging').addToUi();
}
function updateResourceWording() {
  const s=sheet_().getSheetByName('CompleteList'), rows=s.getDataRange().getDisplayValues();
  const hit=rows.map((r,i)=>[r,i+1]).filter(([r])=>r[0]==='RequestedItem'&&r[1]==='requestedResource'&&r[35]==='ramo:requestedResource');
  if(hit.length!==1)throw Error('Expected exactly one requestedResource slot.');
  const n=hit[0][1];s.getRange(n,3).setValue('Requested resource IRI');s.getRange(n,5).setValue('IRI of the resource requested.');
}
function openRamoStaging() {
  sheet_();const ui=SpreadsheetApp.getUi();
  const url=PropertiesService.getScriptProperties().getProperty('RAMO_PUBLISHER_URL')||'';
  if(!/^https:\/\/script\.google\.com\/macros\/s\/[A-Za-z0-9_-]+\/exec$/.test(url))return ui.alert('Configure RAMO_PUBLISHER_URL. No staging request was sent.');
  ui.showModalDialog(HtmlService.createHtmlOutput('<p><a target="_blank" rel="noopener" href="'+url+'">Enter the change note and sync to staging</a></p><p>The note is saved in this spreadsheet’s Log tab.</p>'),'RAMO staging');
}
function applyRamoAlpha() {
  const b=sheet_(), ui=SpreadsheetApp.getUi(), s=b.getSheetByName('CompleteList'), ev=b.getSheetByName('EnumeratedValues'), dt=b.getSheetByName('DataTypes');
  if(ui.alert('Reviewed alpha fields','Update the RAMO authoring fields for accounts, names, time and funding choices? This does not publish an ontology.',ui.ButtonSet.YES_NO)!==ui.Button.YES)return;
  const lock=LockService.getDocumentLock();lock.waitLock(5000);
  try{
    const rows=s.getDataRange().getDisplayValues(), key=(a,b)=>a+'|'+b, ix=new Map();
    for(let i=2;i<rows.length;i++){if(!rows[i][0])continue;const k=key(rows[i][0],rows[i][1]);if(ix.has(k))throw Error('Duplicate field: '+k);ix.set(k,i+1);}
    if(ix.has('Person|firstName'))throw Error('This migration was already applied or the source differs. No change made.');
    const before=(c,k,uri)=>{const n=ix.get(key(c,k));if(!n||rows[n-1][k?35:34]!==uri)throw Error('Unexpected source: '+key(c,k));return n;};
    const edits=[],rem=[];
    const field=(c,old,from,k,uri,label,desc,range,card)=>{const n=before(c,old,from);edits.push([n,{2:k,3:label,5:desc,6:card,7:range==='string'?'':range,8:range==='string'?'string':'',11:'',12:'',13:card.startsWith('1')?'true':'',36:uri}]);};
    for(const [old,k] of [['givenName','firstName'],['familyName','lastName']]){
      const label=k==='firstName'?'first name':'last name';field('Person',old,'foaf:'+old,k,'foaf:'+k,label,'The '+label+' of a person.','string','0..1');}
    for(const [c,k,uri] of [['AccessRequest','creator','dct:creator'],['AccessEvaluation','recordedByAccount','ramo:recordedByAccount'],['Message','creator','dct:creator'],['Message','recipientAccount','ramo:recipientAccount']])rem.push(before(c,k,uri));
    for(const c of ['AccessRequest','Revision'])field(c,'modifiedBy','ramo:modifiedBy','modifiedBy','ramo:modifiedBy','modified by','Account responsible for the recorded modification.','UserAccount','0..1');
    field('Message','senderAccount','ramo:senderAccount','sender','ramo:sender','sender','Account that sent the message.','UserAccount','1..1');
    field('Message','recipient','ramo:recipient','recipient','ramo:recipient','recipient','Account to which the message is addressed.','UserAccount','0..*');
    field('EvaluationPanel','member','ramo:member','member','ramo:member','member','Account of a member of the evaluation panel.','UserAccount','1..*');
    field('AccessEvaluation','issuedBy','ramo:issuedBy','issuedBy','ramo:issuedBy','issued by','Account that issues the evaluation.','UserAccount','0..1');
    for(const [c,k,card] of [['UserFeedback','reviewAuthor','1..1'],['ProviderFeedback','creator','0..1']])field(c,k,'dct:creator','reviewAuthor','ramo:reviewAuthor','review author','Account that provided the feedback.','UserAccount',card);
    edits.push([before('ExternalRelatedReference','','evorao:ExternalRelatedReference'),{5:'A reference that permits to retrieve an item from an external provider.'}],[before('Interval','','time:Interval'),{5:'A temporal entity with an extent or duration.'}]);
    if(ix.has('Instant|')||dt.getDataRange().getDisplayValues().some(r=>r[0]==='timestampWithOffset'))throw Error('Unexpected existing time fields.');
    const values=ev.getRange('A6:C7').getDisplayValues();if(values[0].join('|')!=='FundingFallbackChoice|continueWithoutFunding|ramo:continueWithoutFunding'||values[1].join('|')!=='FundingFallbackChoice|withdrawIfNotFunded|ramo:withdrawIfNotFunded')throw Error('Unexpected funding choices.');
    const write=(n,obj)=>Object.entries(obj).forEach(([col,val])=>s.getRange(n,Number(col)).setValue(val));
    // Copy formatting only. Preserve existing native formulas; added field domain cells use the native pattern.
    const extra=[
      ['Interval','hasBeginning','has beginning','Beginning of a temporal entity.','Instant','','time:hasBeginning'],
      ['Interval','hasEnd','has end','End of a temporal entity.','Instant','','time:hasEnd'],
      ['Instant','','Time instant','A temporal entity with zero extent or duration.','','','time:Instant'],
      ['Instant','inXSDDate','in XSD date','Position of an instant expressed as a date.','','date','time:inXSDDate'],
      ['Instant','inXSDDateTimeStamp','in XSD date-time-stamp','Position of an instant expressed as a timestamp with a timezone.','','timestampWithOffset','time:inXSDDateTimeStamp']];
    edits.push([before('RequestedItem','requestedResource','ramo:requestedResource'),{3:'Requested resource IRI',5:'IRI of the resource requested.'}]);
    edits.forEach(([n,obj])=>write(n,obj));ev.getRange('B6:B7').setValues([['continue without funding'],['withdraw if not funded']]);
    dt.appendRow(['timestampWithOffset','XSDDateTime','xsd:dateTimeStamp','A date and time with a timezone.']);
    const after=ix.get('Interval|');s.insertRowsAfter(after,extra.length);
    extra.forEach(([c,k,label,desc,range,dtype,iri],i)=>{const n=after+1+i,ref=k?(range?ix.get('Message|senderAccount'):ix.get('Person|givenName')):after;
      s.getRange(ref,1,1,s.getLastColumn()).copyTo(s.getRange(n,1,1,s.getLastColumn()),SpreadsheetApp.CopyPasteType.PASTE_FORMAT,false);
      write(n,{1:c,2:k,3:label,5:desc,6:k?'0..1':'n/a',7:range,8:dtype,35:k?'':iri,36:k?iri:'',44:k?(range?'Object':'Data'):'Relation'});if(k)s.getRange(n,9).setFormula('=A'+n);});
    rem.sort((a,b)=>b-a).forEach(n=>s.deleteRow(n>after?n+extra.length:n));
    SpreadsheetApp.flush();ui.alert('RAMO authoring fields updated. Check the derived tabs before running staging.');
  }finally{lock.releaseLock();}
}
