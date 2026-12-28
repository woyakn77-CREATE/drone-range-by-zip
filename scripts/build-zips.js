const G=require('path').join(__dirname,'../node_modules/'),fs=require('fs');
const A=require(G+'us-zips/object.js'),B=require(G+'zipcodes/lib/codes.js').codes;
const o=[...new Set([...Object.keys(A),...Object.keys(B)])].filter(z=>/^\d{5}$/.test(z)).sort();
let far=[],rows=['zip,lat,lon,city,state'],noCity=0,skip=0;
for(const z of o){const a=A[z],b=B[z];const la=a?a.latitude:b.latitude,lo=a?a.longitude:b.longitude;
 if(!isFinite(la)||!isFinite(lo)||(!la&&!lo)||(b&&/^(AA|AE|AP)$/.test(b.state))){skip++;continue}
 if(a&&b){const m=Math.hypot((a.latitude-b.latitude)*69,(a.longitude-b.longitude)*55);if(m>60)far.push([z,b.city,b.state,Math.round(m)])}
 if(!b)noCity++;
 rows.push([z,la.toFixed(3),lo.toFixed(3),b?b.city.replace(/,/g,' '):'',b?b.state:''].join(','))}
fs.writeFileSync(G+'../zips.csv',rows.join('\n')+'\n');
console.log(rows.length-1,'skip',skip,'nocity',noCity,'disagree>60mi',far.length,JSON.stringify(far.slice(0,15)));
console.log([...new Set(rows.slice(1).map(r=>r.split(',')[4]))].join(' '));
for(const z of ['33130','53403','30303','20001','60601','80202','00901','99501','96813'])console.log(rows.find(r=>r.startsWith(z)));
