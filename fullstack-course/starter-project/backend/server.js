require('dotenv').config();
const express=require('express');const cors=require('cors');const mongoose=require('mongoose');const routes=require('./src/routes/courses');
const app=express();app.use(cors({origin:process.env.CLIENT_ORIGIN||'http://localhost:5173'}));app.use(express.json({limit:'20kb'}));
app.get('/api/health',(_req,res)=>res.json({status:'ok'}));app.use('/api/courses',routes);
app.use((err,_req,res,_next)=>{console.error(err.message);res.status(err.status||500).json({message:err.status?err.message:'حدث خطأ داخلي'});});
async function start(){if(!process.env.MONGODB_URI)throw new Error('MONGODB_URI is required');await mongoose.connect(process.env.MONGODB_URI);app.listen(process.env.PORT||5000,()=>console.log('API ready'));}
start().catch(e=>{console.error('Startup failed:',e.message);process.exit(1)});
