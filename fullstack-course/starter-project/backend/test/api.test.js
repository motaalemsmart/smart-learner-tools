const {test,before,after,beforeEach}=require('node:test');
const assert=require('node:assert/strict');
const mongoose=require('mongoose');
const request=require('supertest');
const app=require('../app');
const Course=require('../src/models/Course');

before(async()=>{
  if(!process.env.MONGODB_URI) throw new Error('MONGODB_URI is required for API integration tests');
  await mongoose.connect(process.env.MONGODB_URI);
});
after(async()=>{await mongoose.disconnect()});
beforeEach(async()=>{await Course.deleteMany({})});

test('GET /api/health returns service status',async()=>{
  const res=await request(app).get('/api/health');
  assert.equal(res.status,200);assert.deepEqual(res.body,{status:'ok'});
});
test('GET /api/courses returns an empty list initially',async()=>{
  const res=await request(app).get('/api/courses');
  assert.equal(res.status,200);assert.deepEqual(res.body,[]);
});
test('POST creates a course and applies model defaults',async()=>{
  const res=await request(app).post('/api/courses').send({title:'React Basics',description:'Intro',level:'Beginner'});
  assert.equal(res.status,201);assert.equal(res.body.title,'React Basics');assert.equal(res.body.active,true);assert.ok(res.body._id);
});
test('POST rejects missing or short titles and invalid levels',async()=>{
  assert.equal((await request(app).post('/api/courses').send({title:' '})).status,400);
  assert.equal((await request(app).post('/api/courses').send({title:'A'})).status,400);
  assert.equal((await request(app).post('/api/courses').send({title:'Valid title',level:'Expert'})).status,400);
});
test('POST rejects invalid description types and oversized descriptions',async()=>{
  assert.equal((await request(app).post('/api/courses').send({title:'Valid title',description:123})).status,400);
  assert.equal((await request(app).post('/api/courses').send({title:'Valid title',description:'x'.repeat(1001)})).status,400);
});
test('GET by id returns a course, 400 for malformed id, and 404 for missing id',async()=>{
  const created=await Course.create({title:'Find Me'});
  assert.equal((await request(app).get('/api/courses/'+created.id)).status,200);
  assert.equal((await request(app).get('/api/courses/not-an-id')).status,400);
  assert.equal((await request(app).get('/api/courses/507f1f77bcf86cd799439011')).status,404);
});
test('PATCH updates allowed fields and ignores unapproved fields',async()=>{
  const created=await Course.create({title:'Old title'});
  const res=await request(app).patch('/api/courses/'+created.id).send({title:'New title',level:'Advanced',isAdmin:true});
  assert.equal(res.status,200);assert.equal(res.body.title,'New title');assert.equal(res.body.level,'Advanced');assert.equal(res.body.isAdmin,undefined);
});
test('PATCH rejects invalid values and handles missing records',async()=>{
  const created=await Course.create({title:'A valid title'});
  assert.equal((await request(app).patch('/api/courses/'+created.id).send({title:'x'})).status,400);
  assert.equal((await request(app).patch('/api/courses/'+created.id).send({level:'Expert'})).status,400);
  assert.equal((await request(app).patch('/api/courses/'+created.id).send({active:'yes'})).status,400);
  assert.equal((await request(app).patch('/api/courses/507f1f77bcf86cd799439011').send({title:'Another title'})).status,404);
});
test('DELETE removes a course and returns 404 on repeat',async()=>{
  const created=await Course.create({title:'Delete Me'});
  assert.equal((await request(app).delete('/api/courses/'+created.id)).status,200);
  assert.equal((await request(app).delete('/api/courses/'+created.id)).status,404);
});
test('malformed JSON receives a 400 response',async()=>{
  const res=await request(app).post('/api/courses').set('Content-Type','application/json').send('{"title":');
  assert.equal(res.status,400);
});
