
1.	What the Application Does (User Flow)
This project is a simple cloud-based Notes application that allows users to:
•	Create a note with a title and content.
•	View all saved notes.
•	Delete any notes that are no longer required.
A web interface hosted on Amazon S3 is accessed by a user.
Amazon API Gateway connects the frontend to the backend, which uses AWS Lambda functions to store and retrieve notes from Amazon DynamoDB.

2.	Architecture Overview
The application follows a fully serverless architecture:
i.	Frontend: Static website hosted on Amazon S3 (index.html, script.js)
ii.	API Layer: Amazon API Gateway (HTTP API)
iii.	Compute:
AWS Lambda functions:
a.	CreateNote
b.	GetNotes
c.	DeleteNote
iv.	Database: Amazon DynamoDB (Notes table)
v.	Monitoring & Logs: Amazon CloudWatch (Lambda logs and error tracking)

3.	API Endpoints
Method	Endpoint	Description
POST	/notes	Create a new note
GET	/notes	Retrieve all notes
DELETE	/notes/{id}	Delete a note by ID




4.	Cloud and Security Practices  
•	A specific IAM role with only the necessary DynamoDB permissions is used by each Lambda function.
•	The application does not contain any hard-coded credentials or secrets.
•	API Gateway has been configured with CORS to enable browser access.
•	Only IAM roles used by the Lambda functions are permitted to access the DynamoDB table.

5.	Monitoring & Reliability (Design-Level)
•	Amazon CloudWatch keeps track of Lambda execution logs and problems.
•	CloudWatch logs were used to find and fix errors such as authorization problems.
•	Future improvements may include:
•	CloudWatch error rate alarms  
•	Request latency monitoring

