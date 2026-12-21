const express=require('express');
const mongoose=require('mongoose');
const Course=require('../models/Course');
const router=express.Router();
const levels=['Beginner','Intermediate','Advanced'];

router.get('/',async(_req,res,next)=>{
  try{res.json(await Course.find().sort({createdAt:-1}).lean())}catch(e){next(e)}
});
router.get('/:id',async(req,res,next)=>{
  try{
    if(!mongoose.isValidObjectId(req.params.id)) return res.status(400).json({message:'معرّف غير صالح'});
    const c=await Course.findById(req.params.id).lean();
    if(!c) return res.status(404).json({message:'الدورة غير موجودة'});
    res.json(c);
  }catch(e){next(e)}
});
router.post('/',async(req,res,next)=>{
  try{
    const {title,description='',level='Beginner'}=req.body||{};
    if(typeof title!=='string'||title.trim().length<2) return res.status(400).json({message:'العنوان مطلوب (حرفان على الأقل)'});
    if(typeof description!=='string'||description.length>1000) return res.status(400).json({message:'الوصف غير صالح'});
    if(!levels.includes(level)) return res.status(400).json({message:'المستوى غير صالح'});
    res.status(201).json(await Course.create({title,description,level}));
  }catch(e){next(e)}
});
router.patch('/:id',async(req,res,next)=>{
  try{
    if(!mongoose.isValidObjectId(req.params.id)) return res.status(400).json({message:'معرّف غير صالح'});
    const updates={};
    for(const k of ['title','description','level','active']) if(req.body[k]!==undefined) updates[k]=req.body[k];
    if(updates.title!==undefined&&(typeof updates.title!=='string'||updates.title.trim().length<2)) return res.status(400).json({message:'العنوان غير صالح'});
    if(updates.description!==undefined&&(typeof updates.description!=='string'||updates.description.length>1000)) return res.status(400).json({message:'الوصف غير صالح'});
    if(updates.level!==undefined&&!levels.includes(updates.level)) return res.status(400).json({message:'المستوى غير صالح'});
    if(updates.active!==undefined&&typeof updates.active!=='boolean') return res.status(400).json({message:'حالة الدورة غير صالحة'});
    const c=await Course.findByIdAndUpdate(req.params.id,updates,{new:true,runValidators:true});
    if(!c) return res.status(404).json({message:'الدورة غير موجودة'});
    res.json(c);
  }catch(e){next(e)}
});
router.delete('/:id',async(req,res,next)=>{
  try{
    if(!mongoose.isValidObjectId(req.params.id)) return res.status(400).json({message:'معرّف غير صالح'});
    const c=await Course.findByIdAndDelete(req.params.id);
    if(!c) return res.status(404).json({message:'الدورة غير موجودة'});
    res.json({message:'تم حذف الدورة',id:c._id});
  }catch(e){next(e)}
});
module.exports=router;
