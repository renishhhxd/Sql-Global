TOPIC_DATABASES = {

    "topic_like": {
        "tables": ["customers"],
        "schema": """
CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT, email TEXT, city TEXT, phone TEXT);
INSERT INTO customers VALUES
(1,'Aarav Shah','aarav.shah@gmail.com','Mumbai','9825011111'),
(2,'Aanya Patel','aanya.p@yahoo.com','Ahmedabad','9879022222'),
(3,'Bhavin Mehta','bhavin@gmail.com','Surat','9898033333'),
(4,'Charu Desai','charu.desai@outlook.com','Rajkot','8238044444'),
(5,'Dev Anand','dev.anand@gmail.com','Mumbai','9825055555'),
(6,'Disha Joshi','disha@yahoo.com','Junagadh','9712066666'),
(7,'Esha Rao','esha.rao@gmail.com','Pune','9925077777'),
(8,'Farhan Khan','farhan_k@outlook.com','Surat','8140088888'),
(9,'Gita Nair','gita.nair@gmail.com','Kochi','9879099999'),
(10,'Harsh Vora','harsh.vora@company.in','Ahmedabad','9825010101'),
(11,'Ishaan Roy','ishaan@company.in','Kolkata','9898020202'),
(12,'Jaya Menon','jaya_menon@yahoo.com','Kochi','7600030303'),
(13,'Karan Malhotra','karan.m@gmail.com','Delhi','9712040404'),
(14,'Leena Shah','leena.shah@gmail.com','Mumbai','9925050505');
""",
    },

    "topic_in": {
        "tables": ["departments", "employees"],
        "schema": """
CREATE TABLE departments (dept_id INTEGER PRIMARY KEY, dept_name TEXT, location TEXT);
CREATE TABLE employees (emp_id INTEGER PRIMARY KEY, name TEXT, dept_id INTEGER, city TEXT, salary INTEGER, grade TEXT);
INSERT INTO departments VALUES
(1,'Sales','Mumbai'),(2,'IT','Pune'),(3,'HR','Delhi'),(4,'Finance','Mumbai'),(5,'Support','Chennai');
INSERT INTO employees VALUES
(1,'Rohan',1,'Mumbai',42000,'B'),(2,'Sneha',2,'Pune',68000,'A'),
(3,'Amit',2,'Mumbai',55000,'B'),(4,'Priya',3,'Delhi',39000,'C'),
(5,'Vikram',1,'Delhi',47000,'B'),(6,'Neha',4,'Mumbai',72000,'A'),
(7,'Sanjay',5,'Chennai',31000,'C'),(8,'Kavya',2,'Pune',61000,'A'),
(9,'Manish',4,'Delhi',58000,'B'),(10,'Tanvi',3,'Pune',36000,'C'),
(11,'Arjun',1,'Chennai',45000,'B'),(12,'Divya',5,'Mumbai',33000,'C');
""",
    },

    "topic_not": {
        "tables": ["products"],
        "schema": """
CREATE TABLE products (product_id INTEGER PRIMARY KEY, name TEXT, category TEXT, price INTEGER, in_stock INTEGER);
INSERT INTO products VALUES
(1,'Laptop','Electronics',55000,1),(2,'Phone','Electronics',22000,1),
(3,'Headphones','Electronics',3500,0),(4,'Desk','Furniture',9000,1),
(5,'Chair','Furniture',6500,0),(6,'Notebook','Stationery',120,1),
(7,'Pen','Stationery',20,1),(8,'Backpack','Accessories',1800,0),
(9,'Watch','Accessories',7500,1),(10,'Lamp','Furniture',1500,1),
(11,'Mouse','Electronics',700,1),(12,'Stapler','Stationery',250,0);
""",
    },

    "topic_neq": {
        "tables": ["orders"],
        "schema": """
CREATE TABLE orders (order_id INTEGER PRIMARY KEY, customer TEXT, status TEXT, amount INTEGER, payment TEXT);
INSERT INTO orders VALUES
(1,'Aarav','Delivered',1200,'UPI'),(2,'Bhavin','Pending',800,'Card'),
(3,'Charu','Cancelled',450,'UPI'),(4,'Dev','Delivered',2300,'Cash'),
(5,'Esha','Shipped',1500,'Card'),(6,'Farhan','Delivered',700,'UPI'),
(7,'Gita','Pending',950,'Cash'),(8,'Harsh','Shipped',3100,'Card'),
(9,'Ishaan','Cancelled',600,'Card'),(10,'Jaya','Delivered',1800,'UPI'),
(11,'Karan','Pending',1250,'UPI'),(12,'Leena','Delivered',2700,'Card'),
(13,'Meera','Shipped',400,'Cash'),(14,'Neel','Delivered',1200,'Cash');
""",
    },

    "topic_union": {
        "tables": ["club_chess", "club_music"],
        "schema": """
CREATE TABLE club_chess (member_id INTEGER PRIMARY KEY, name TEXT, city TEXT, age INTEGER);
CREATE TABLE club_music (member_id INTEGER PRIMARY KEY, name TEXT, city TEXT, age INTEGER);
INSERT INTO club_chess VALUES
(1,'Aarav','Mumbai',20),(2,'Bhavin','Surat',22),(3,'Charu','Rajkot',19),
(4,'Dev','Mumbai',24),(5,'Esha','Pune',21),(6,'Farhan','Surat',23),(7,'Gita','Kochi',20);
INSERT INTO club_music VALUES
(1,'Charu','Rajkot',19),(2,'Dev','Mumbai',24),(3,'Harsh','Ahmedabad',25),
(4,'Ishaan','Kolkata',22),(5,'Jaya','Kochi',21),(6,'Esha','Pune',21),
(7,'Karan','Delhi',26),(8,'Bhavin','Surat',23);
""",
    },

    "topic_union_all": {
        "tables": ["sales_jan", "sales_feb"],
        "schema": """
CREATE TABLE sales_jan (sale_id INTEGER PRIMARY KEY, product TEXT, qty INTEGER, amount INTEGER);
CREATE TABLE sales_feb (sale_id INTEGER PRIMARY KEY, product TEXT, qty INTEGER, amount INTEGER);
INSERT INTO sales_jan VALUES
(1,'Pen',10,100),(2,'Notebook',5,250),(3,'Bag',2,1600),(4,'Pen',4,40),(5,'Marker',6,180);
INSERT INTO sales_feb VALUES
(1,'Pen',10,100),(2,'Notebook',8,400),(3,'Pen',4,40),
(4,'Folder',7,210),(5,'Bag',1,800),(6,'Marker',6,180);
""",
    },

    "topic_except": {
        "tables": ["all_students", "exam_math", "exam_science"],
        "schema": """
CREATE TABLE all_students (student_id INTEGER PRIMARY KEY, name TEXT, city TEXT);
CREATE TABLE exam_math (student_id INTEGER, marks INTEGER);
CREATE TABLE exam_science (student_id INTEGER, marks INTEGER);
INSERT INTO all_students VALUES
(1,'Aarav','Mumbai'),(2,'Bhavin','Surat'),(3,'Charu','Rajkot'),(4,'Dev','Mumbai'),
(5,'Esha','Pune'),(6,'Farhan','Surat'),(7,'Gita','Kochi'),(8,'Harsh','Ahmedabad');
INSERT INTO exam_math VALUES (1,78),(2,45),(4,88),(5,52),(7,91);
INSERT INTO exam_science VALUES (1,66),(3,72),(4,59),(6,81),(7,38);
""",
    },

    "topic_intersect": {
        "tables": ["python_class", "sql_class"],
        "schema": """
CREATE TABLE python_class (name TEXT, city TEXT, marks INTEGER);
CREATE TABLE sql_class (name TEXT, city TEXT, marks INTEGER);
INSERT INTO python_class VALUES
('Aarav','Mumbai',78),('Bhavin','Surat',64),('Charu','Rajkot',88),('Dev','Mumbai',52),
('Esha','Pune',91),('Farhan','Surat',45),('Gita','Kochi',70);
INSERT INTO sql_class VALUES
('Charu','Rajkot',88),('Dev','Mumbai',60),('Esha','Pune',91),('Harsh','Ahmedabad',73),
('Aarav','Mumbai',78),('Jaya','Kochi',66),('Gita','Kochi',82);
""",
    },

    "topic_between": {
        "tables": ["results", "students"],
        "schema": """
CREATE TABLE results (result_id INTEGER PRIMARY KEY, student TEXT, subject TEXT, marks INTEGER, exam_date TEXT);
CREATE TABLE students (name TEXT, age INTEGER);
INSERT INTO results VALUES
(1,'Aarav','Math',78,'2024-01-10'),(2,'Bhavin','Math',45,'2024-01-10'),
(3,'Charu','Science',88,'2024-01-15'),(4,'Dev','Math',92,'2024-01-18'),
(5,'Esha','Science',52,'2024-01-20'),(6,'Farhan','English',67,'2024-01-22'),
(7,'Gita','English',74,'2024-02-02'),(8,'Harsh','Math',59,'2024-02-05'),
(9,'Ishaan','Science',81,'2024-02-10'),(10,'Jaya','English',95,'2024-02-14'),
(11,'Karan','Math',33,'2024-02-20'),(12,'Leena','Science',70,'2024-02-25'),
(13,'Meera','English',60,'2024-03-03'),(14,'Neel','Math',85,'2024-03-08');
INSERT INTO students VALUES
('Aarav',20),('Bhavin',22),('Charu',19),('Dev',24),('Esha',21),('Farhan',23),('Gita',20),
('Harsh',25),('Ishaan',22),('Jaya',21),('Karan',26),('Leena',23),('Meera',19),('Neel',22);
""",
    },

    "topic_logical": {
        "tables": ["cars"],
        "schema": """
CREATE TABLE cars (car_id INTEGER PRIMARY KEY, brand TEXT, model TEXT, year INTEGER, price INTEGER, fuel TEXT, seats INTEGER);
INSERT INTO cars VALUES
(1,'Toyota','Camry',2020,28000,'Petrol',5),(2,'Honda','City',2019,15000,'Petrol',5),
(3,'Tata','Nexon',2022,14000,'Diesel',5),(4,'Hyundai','Creta',2021,18000,'Diesel',5),
(5,'Maruti','Swift',2018,8000,'Petrol',5),(6,'Mahindra','XUV700',2023,26000,'Diesel',7),
(7,'Kia','Carens',2022,17000,'Petrol',7),(8,'Tata','Tiago',2021,9000,'CNG',5),
(9,'Maruti','Ertiga',2020,12000,'CNG',7),(10,'Honda','Amaze',2017,7000,'Diesel',5),
(11,'Toyota','Innova',2019,24000,'Diesel',7),(12,'Hyundai','i20',2022,11000,'Petrol',5),
(13,'Maruti','Dzire',2023,10000,'CNG',5),(14,'Mahindra','Thar',2021,20000,'Diesel',4);
""",
    },

    "topic_exists": {
        "tables": ["customers", "orders", "returns"],
        "schema": """
CREATE TABLE customers (customer_id INTEGER PRIMARY KEY, name TEXT, city TEXT);
CREATE TABLE orders (order_id INTEGER PRIMARY KEY, customer_id INTEGER, amount INTEGER, status TEXT);
CREATE TABLE returns (return_id INTEGER PRIMARY KEY, order_id INTEGER, reason TEXT);
INSERT INTO customers VALUES
(1,'Aarav','Mumbai'),(2,'Bhavin','Surat'),(3,'Charu','Rajkot'),(4,'Dev','Mumbai'),
(5,'Esha','Pune'),(6,'Farhan','Surat'),(7,'Gita','Kochi');
INSERT INTO orders VALUES
(1,1,1200,'Delivered'),(2,1,800,'Delivered'),(3,2,450,'Cancelled'),
(4,4,2300,'Delivered'),(5,4,150,'Pending'),(6,5,3100,'Delivered'),
(7,2,700,'Delivered'),(8,6,500,'Cancelled'),(9,1,2600,'Pending');
INSERT INTO returns VALUES (1,2,'Damaged'),(2,4,'Wrong item'),(3,6,'Damaged');
""",
    },

    "topic_case": {
        "tables": ["scores", "payments"],
        "schema": """
CREATE TABLE scores (id INTEGER PRIMARY KEY, student TEXT, marks INTEGER, attendance INTEGER, city TEXT);
CREATE TABLE payments (payment_id INTEGER PRIMARY KEY, student TEXT, amount INTEGER, method TEXT);
INSERT INTO scores VALUES
(1,'Aarav',92,95,'Mumbai'),(2,'Bhavin',78,88,'Surat'),(3,'Charu',65,72,'Rajkot'),
(4,'Dev',45,60,'Mumbai'),(5,'Esha',83,91,'Pune'),(6,'Farhan',58,79,'Surat'),
(7,'Gita',71,85,'Kochi'),(8,'Harsh',34,55,'Ahmedabad'),(9,'Ishaan',88,93,'Kolkata'),
(10,'Jaya',52,68,'Kochi'),(11,'Karan',96,98,'Delhi'),(12,'Leena',67,81,'Mumbai');
INSERT INTO payments VALUES
(1,'Aarav',5000,'UPI'),(2,'Bhavin',3000,'Cash'),(3,'Charu',5000,'Card'),
(4,'Dev',2000,'UPI'),(5,'Esha',5000,'Card'),(6,'Farhan',3000,'Cash'),
(7,'Gita',5000,'UPI'),(8,'Aarav',1500,'Cash'),(9,'Dev',2500,'Card'),(10,'Harsh',1000,'Cash');
""",
    },

    "topic_subquery": {
        "tables": ["departments", "employees"],
        "schema": """
CREATE TABLE departments (dept_id INTEGER PRIMARY KEY, dept_name TEXT, budget INTEGER);
CREATE TABLE employees (emp_id INTEGER PRIMARY KEY, name TEXT, dept_id INTEGER, salary INTEGER, hire_year INTEGER);
INSERT INTO departments VALUES
(1,'Engineering',900000),(2,'Marketing',400000),(3,'Finance',500000),(4,'Operations',350000);
INSERT INTO employees VALUES
(1,'Anil',1,72000,2018),(2,'Bela',1,85000,2016),(3,'Chirag',1,64000,2021),
(4,'Deepa',2,48000,2019),(5,'Ekta',2,52000,2017),(6,'Farid',3,61000,2015),
(7,'Gauri',3,58000,2020),(8,'Hemant',3,77000,2014),(9,'Indu',4,39000,2022),
(10,'Jatin',4,43000,2018),(11,'Kiran',1,91000,2013),(12,'Lopa',2,45000,2022);
""",
    },

    "topic_aggregate": {
        "tables": ["sales"],
        "schema": """
CREATE TABLE sales (sale_id INTEGER PRIMARY KEY, rep TEXT, region TEXT, product TEXT, units INTEGER, price INTEGER, discount INTEGER, sale_date TEXT);
INSERT INTO sales VALUES
(1,'Anita','North','Laptop',3,55000,5,'2024-01-05'),(2,'Bipin','South','Phone',10,22000,NULL,'2024-01-12'),
(3,'Anita','North','Phone',4,22000,10,'2024-01-20'),(4,'Chetan','East','Tablet',6,18000,NULL,'2024-02-02'),
(5,'Divya','West','Laptop',2,55000,0,'2024-02-10'),(6,'Bipin','South','Tablet',8,18000,5,'2024-02-15'),
(7,'Chetan','East','Phone',5,22000,NULL,'2024-02-28'),(8,'Divya','West','Phone',7,22000,10,'2024-03-04'),
(9,'Anita','North','Tablet',9,18000,NULL,'2024-03-12'),(10,'Bipin','South','Laptop',1,55000,0,'2024-03-18'),
(11,'Chetan','East','Laptop',4,55000,5,'2024-03-25'),(12,'Divya','West','Tablet',3,18000,NULL,'2024-04-02'),
(13,'Anita','North','Phone',2,22000,10,'2024-04-09'),(14,'Bipin','South','Phone',6,22000,NULL,'2024-04-15');
""",
    },

    "topic_string": {
        "tables": ["contacts"],
        "schema": """
CREATE TABLE contacts (id INTEGER PRIMARY KEY, full_name TEXT, email TEXT, phone TEXT, city TEXT, code TEXT);
INSERT INTO contacts VALUES
(1,'Aarav Shah','aarav.shah@gmail.com','98250-11111','Mumbai','MUM-001'),
(2,'Bhavin Mehta','bhavin@yahoo.com','98790-22222','Surat','SUR-014'),
(3,'Charu Desai','charu.desai@outlook.com','82380-44444','Rajkot','RAJ-102'),
(4,'Dev Anand','dev.anand@gmail.com','98250-55555','Mumbai','MUM-017'),
(5,'Esha Rao','esha@company.in','99250-77777','Pune','PUN-005'),
(6,'Farhan Khan','farhan.k@gmail.com','81400-88888','Surat','SUR-021'),
(7,'Gita Nair','gita.nair@yahoo.com','98790-99999','Kochi','KOC-009'),
(8,'Harsh Vora','harsh@company.in','98250-10101','Ahmedabad','AHM-044');
""",
    },

    "topic_numeric": {
        "tables": ["invoices"],
        "schema": """
CREATE TABLE invoices (inv_id INTEGER PRIMARY KEY, customer TEXT, subtotal REAL, tax_pct INTEGER, balance INTEGER, items INTEGER, weight_g INTEGER);
INSERT INTO invoices VALUES
(1,'Aarav',1250.50,18,-230,7,1530),(2,'Bhavin',899.99,12,150,3,450),
(3,'Charu',2300.00,18,0,12,3200),(4,'Dev',455.75,5,-75,2,280),
(5,'Esha',3150.20,18,520,15,4100),(6,'Farhan',760.40,12,-10,5,910),
(7,'Gita',1980.00,5,300,9,2600),(8,'Harsh',120.60,0,-45,1,95);
""",
    },

    "topic_upper": {
        "tables": ["users"],
        "schema": """
CREATE TABLE users (user_id INTEGER PRIMARY KEY, username TEXT, first_name TEXT, last_name TEXT, country_code TEXT, email TEXT);
INSERT INTO users VALUES
(1,'aarav_s','aarav','shah','in','Aarav.Shah@Gmail.com'),
(2,'BHAVIN99','Bhavin','MEHTA','IN','bhavin@Yahoo.com'),
(3,'charuD','CHARU','desai','in','CHARU.DESAI@OUTLOOK.COM'),
(4,'Dev_A','dev','Anand','us','dev.anand@Gmail.com'),
(5,'eshaR','Esha','rao','UK','Esha@Company.in'),
(6,'farhan_k','FARHAN','khan','In','Farhan.K@gmail.com'),
(7,'GitaN','gita','NAIR','ae','gita.nair@Yahoo.com'),
(8,'harsh_v','Harsh','vora','US','HARSH@company.IN');
""",
    },

    "topic_ltrim": {
        "tables": ["entries"],
        "schema": """
CREATE TABLE entries (entry_id INTEGER PRIMARY KEY, name TEXT, code TEXT, tag TEXT, note TEXT);
INSERT INTO entries VALUES
(1,'  Aarav Shah','000123','##urgent','  Pay fee'),
(2,'    Bhavin Mehta','007890','#review','Check form'),
(3,'Charu Desai','000045','###done','   Call back'),
(4,' Dev Anand','120300','#urgent','  Send mail'),
(5,'      Esha Rao','000009','##review','Update'),
(6,'Farhan Khan','001500','#done','    Print copy'),
(7,'   Gita Nair','000770','###urgent',' Book room'),
(8,'  Harsh Vora','010101','##done','Plan trip abroad');
""",
    },

    "topic_rtrim": {
        "tables": ["records"],
        "schema": """
CREATE TABLE records (record_id INTEGER PRIMARY KEY, name TEXT, city TEXT, remark TEXT, amount_text TEXT);
INSERT INTO records VALUES
(1,'Aarav Shah  ','Mumbai   ','Paid!!','12.500'),
(2,'Bhavin Mehta ','Surat ','Pending!','8.250'),
(3,'Charu Desai','Rajkot    ','Paid.','100.200'),
(4,'Dev Anand    ','Mumbai','Paid!!!','7.500'),
(5,'Esha Rao ','Pune  ','Late..','45.125'),
(6,'Farhan Khan   ','Surat  ','Paid!','9.040'),
(7,'Gita Nair','Kochi ','Pending..','60.750'),
(8,'Harsh Vora  ','Ahmedabad  ','Late!!','5.050');
""",
    },

    "topic_null": {
        "tables": ["staff", "projects"],
        "schema": """
CREATE TABLE staff (staff_id INTEGER PRIMARY KEY, name TEXT, email TEXT, manager_id INTEGER, phone TEXT, bonus INTEGER);
CREATE TABLE projects (project_id INTEGER PRIMARY KEY, title TEXT, lead_id INTEGER, end_date TEXT);
INSERT INTO staff VALUES
(1,'Ravi Kumar','ravi@corp.com',NULL,'9811100001',5000),
(2,'Sita Verma','sita@corp.com',1,NULL,NULL),
(3,'Mohan Das',NULL,1,'9811100003',2000),
(4,'Anita Roy','anita@corp.com',2,'9811100004',NULL),
(5,'Kiran Pal',NULL,2,NULL,1500),
(6,'Lata Shah','lata@corp.com',3,'9811100006',3000),
(7,'Nikhil Jain','nikhil@corp.com',3,NULL,NULL),
(8,'Pooja Iyer',NULL,4,'9811100008',NULL),
(9,'Rahul Sen','rahul@corp.com',4,'9811100009',2500),
(10,'Tina Paul','tina@corp.com',1,'9811100010',NULL);
INSERT INTO projects VALUES
(1,'Website Revamp',2,'2024-06-30'),(2,'Mobile App',3,NULL),
(3,'Data Cleanup',NULL,'2024-03-15'),(4,'Cloud Move',1,NULL),
(5,'Security Audit',NULL,NULL),(6,'Training Portal',6,'2024-09-01');
""",
    },
}
