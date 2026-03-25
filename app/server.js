const express = require('express');
const app = express();
const COLOR = process.env.RELEASE_COLOR || 'blue';
app.get('/', (_req,res)=>res.send(`hello from ${COLOR}`));
app.listen(8080, ()=>console.log('app on 8080'));
