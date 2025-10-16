
const express = require('express');
const app = express();
app.use(express.json());

let employees = [
  { id: 152, name: 'Mathi', department: 'HR', salary: 50000 },
  { id: 161, name: 'singam', department: 'Finance', salary: 60000 },
  { id: 90, name: 'Mani', department: 'IT', salary: 70000 }
];

app.get('/', (req, res) => {
  res.send('Welcome to the Employee Management System!');
});

app.get('/employees', (req, res) => {
  res.json(employees);
});

app.get('/employees/:id', (req, res) => {
  const id = Number(req.params.id);
  const emp = employees.find(e => e.id === id);
  if (!emp) return res.status(404).send('Employee not found');
  res.json(emp);
});

app.post('/employees', (req, res) => {
  const emp = req.body;
  if (!emp || !emp.id || !emp.name || !emp.department || !emp.salary) {
    return res.status(400).send('All fields are required');
  }
  employees.push(emp);
  res.status(201).json(emp);
});

app.put('/employees/:id', (req, res) => {
  const id = Number(req.params.id);
  const emp = employees.find(e => e.id === id);
  if (!emp) return res.status(404).send('Employee not found');

  const { name, department, salary } = req.body;
  if (name) emp.name = name;
  if (department) emp.department = department;
  if (salary) emp.salary = salary;

  res.json(emp);
});

app.delete('/employees/:id', (req, res) => {
  const id = Number(req.params.id);
  const before = employees.length;
  employees = employees.filter(e => e.id !== id);
  if (employees.length === before) return res.status(404).send('Employee not found');
  res.send('Employee deleted successfully');
});

const port = 5000;
app.listen(port, () => console.log(`Server running on port ${port}`));