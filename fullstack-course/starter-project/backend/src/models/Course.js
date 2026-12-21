const mongoose=require('mongoose');
const schema=new mongoose.Schema({title:{type:String,required:true,trim:true,minlength:2,maxlength:100},description:{type:String,trim:true,maxlength:1000,default:''},level:{type:String,enum:['Beginner','Intermediate','Advanced'],default:'Beginner'},active:{type:Boolean,default:true}},{timestamps:true});
module.exports=mongoose.model('Course',schema);
