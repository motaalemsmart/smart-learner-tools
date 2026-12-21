const express=require('express');
const cors=require('cors');
const routes=require('./src/routes/courses');
const app=express();
app.use(cors({origin:process.env.CLIENT_ORIGIN||'http://localhost:5173'}));
app.use(express.json({limit:'20kb'}));
app.get('/api/health',(_req,res)=>res.json({status:'ok'}));
app.use('/api/courses',routes);
app.use((err,_req,res,_next)=>{
  if(err.type==='entity.parse.failed') return res.status(400).json({message:'صيغة JSON غير صالحة'});
  if(err.name==='ValidationError'||err.name==='CastError') return res.status(400).json({message:'البيانات المرسلة غير صالحة'});
  if(err.code===11000) return res.status(409).json({message:'هذا السجل موجود بالفعل'});
  console.error(err.message);
  res.status(err.status||500).json({message:err.status?err.message:'حدث خطأ داخلي'});
});
module.exports=app;
