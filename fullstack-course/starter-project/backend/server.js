require('dotenv').config();
const mongoose=require('mongoose');
const app=require('./app');

async function start(){
  if(!process.env.MONGODB_URI) throw new Error('MONGODB_URI is required');
  await mongoose.connect(process.env.MONGODB_URI);
  const port=process.env.PORT||5000;
  app.listen(port,()=>console.log(`API ready on port ${port}`));
}
if(require.main===module){
  start().catch(e=>{console.error('Startup failed:',e.message);process.exit(1)});
}
module.exports={start};
