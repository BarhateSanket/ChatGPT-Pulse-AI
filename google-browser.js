/* Browser-only Google actions. No credentials persisted or sent to our backend. */
(function(root){
  const scopes=['https://www.googleapis.com/auth/documents','https://www.googleapis.com/auth/gmail.compose'];
  function docId(value){const s=String(value||'').trim();let id=s;if(s.startsWith('https://')){const u=new URL(s);if(u.hostname!=='docs.google.com')throw Error('Use a Google Docs URL');id=u.pathname.match(/^\/document\/(?:u\/\d+\/)?d\/([\w-]+)/)?.[1]||'';}if(!/^[\w-]{10,200}$/.test(id))throw Error('Enter a valid Google Doc link or ID');return id;}
  function bytes64(s){let binary='';for(const byte of new TextEncoder().encode(s))binary+=String.fromCharCode(byte);return btoa(binary);}
  function draftRaw(draft){const subject='=?UTF-8?B?'+bytes64(draft.subject)+'?=';return bytes64('Subject: '+subject+'\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n'+bytes64(draft.body).match(/.{1,76}/g).join('\r\n')).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');}
  async function post(url,body,token,send){const response=await send(url,{method:'POST',headers:{Authorization:'Bearer '+token,'Content-Type':'application/json'},body:JSON.stringify(body)});if(!response.ok)throw Error('Google API returned '+response.status+'; check account access and permissions.');return response.json();}
  async function execute({approved,entry,draft,documentId,accessToken,expiresAt},send=root.fetch.bind(root)){
    if(approved!==true)throw Error('Explicit approval required');
    if(!entry?.identified_fee_issue||new Set(entry.fee_evidence_ids||[]).size<2||!draft?.subject||!draft?.body)throw Error('A reviewed report with recurring fee evidence is required');
    const id=docId(documentId);
    if(typeof accessToken!=='string'||!accessToken||!Number.isFinite(expiresAt)||expiresAt<=Date.now())throw Error('Google consent expired; reconnect and analyze again');
    const receipt={};
    try{
      const docs=await post('https://docs.googleapis.com/v1/documents/'+encodeURIComponent(id)+':batchUpdate',{requests:[{insertText:{endOfSegmentLocation:{},text:'\n\n'+JSON.stringify(entry,null,2)+'\n'}}]},accessToken,send);
      receipt.docs={documentId:docs.documentId||id,replies:docs.replies||[]};
      const gmail=await post('https://gmail.googleapis.com/gmail/v1/users/me/drafts',{message:{raw:draftRaw(draft)}},accessToken,send);
      if(!gmail.id)throw Error('Google did not return a draft ID; inspect Gmail before retrying');
      receipt.gmail={id:gmail.id,messageId:gmail.message?.id||null};
      return receipt;
    }catch(error){const e=Error(error.message);e.receipt=receipt;throw e;}
  }
  const api={scopes,docId,draftRaw,execute};if(typeof module!=='undefined')module.exports=api;else root.PulseGoogle=api;
})(globalThis);
