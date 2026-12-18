![[Pasted image 20261218224536.png]]


# **Master Roadmap: เส้นทางสู่การเป็น AI Engineer**

ฉบับวางแผนการเรียน การฝึกปฏิบัติ และเตรียมความพร้อมเข้าสู่ตลาดงาน

ผมจะวางแผนนี้ให้เป็นหลักสูตรที่คุณสามารถนำไปเรียนต่อเนื่องได้ ตั้งแต่พื้นฐานที่จำเป็นไปจนถึงการออกแบบ AI System ระดับ Production

แนวทางที่ใช้คือ **T-shaped AI Engineer**

- มีความรู้กว้างใน Machine Learning, LLM, Data Engineering, Software Engineering และ Cloud
    
- ลงลึกด้าน LLM Application Engineering, Agent Engineering และ AI Evaluation
    
- สามารถสร้างผลิตภัณฑ์ที่ใช้ AI ได้ตั้งแต่การออกแบบจนถึง Production
    
- มีหลักฐานจากการทดลองและ Evaluation มารองรับการตัดสินใจ ไม่พึ่งความรู้สึกว่า Model น่าจะทำงานดี
    

## **1. เป้าหมายปลายทาง**

ก่อนเริ่มเรียน เราต้องกำหนดก่อนว่า AI Engineer ที่เราต้องการเป็นสามารถทำอะไรได้บ้าง

# **AI Engineer Competency Profile**

**Understand**

เข้าใจพื้นฐาน Machine Learning, LLM, Transformer, Embedding และ Inference

**Build**

สร้าง AI Applications, RAG Systems, Agents และ Tool Integrations ได้

**Evaluate**

วัดคุณภาพ Model และ AI Workflow ด้วย Dataset, Metrics และ Experiments ได้

**Engineer**

ออกแบบ Backend, Data Pipeline, Agent Runtime และ Infrastructure ได้

**Operate**

Deploy, Monitor, Secure และปรับปรุง AI Systems หลังเปิดใช้งานได้

**Communicate**

อธิบาย Architecture, Trade-offs, ข้อจำกัด และผลการทดลองให้ทีมเข้าใจได้

**เป้าหมายไม่ใช่การรู้จัก AI Tool ให้มากที่สุด แต่เป็นการมีความสามารถรับโจทย์หนึ่งโจทย์ แล้วสร้างระบบ AI ที่ตอบโจทย์นั้นได้อย่างมีหลักฐานรองรับ**

## **2. ขอบเขตและระยะเวลาของหลักสูตร**

ผมกำหนดแผนหลักไว้ที่ 12 เดือน โดยใช้เวลาเฉลี่ย 10–12 ชั่วโมงต่อสัปดาห์ รวมประมาณ 500–600 ชั่วโมง ทั้งนี้ปรับลดหรือเพิ่มได้ตามภาระเรียนและงาน

|ช่วง|ระยะเวลา|เป้าหมาย|
|---|---|---|
|Foundation|เดือน 1–2|เข้าใจ ML และ LLM|
|LLM Engineering|เดือน 3–4|สร้าง Application และ RAG|
|Agent Engineering|เดือน 5–6|สร้าง Agent Runtime|
|AI Quality|เดือน 7–8|Evaluation, Reliability, Security|
|AI Production|เดือน 9–10|Inference, Data, Infrastructure|
|Career|เดือน 11–12|Capstone และสมัครงาน|

มีจุดหนึ่งที่อยากเน้น: คุณไม่จำเป็นต้องเรียนทุกหัวข้อจากศูนย์ ประสบการณ์ QuantFlow, Backend, Docker, RabbitMQ, RAG และ MCP ที่มีอยู่แล้วสามารถนำมาใช้เป็นฐานได้ แต่เราจะตรวจความเข้าใจและเติมช่องว่างก่อนข้ามไปบทต่อไป

# **Phase 0: เตรียมสภาพแวดล้อมและตรวจพื้นฐาน**

สัปดาห์เตรียมตัว

ก่อนเรียนเนื้อหาหลัก ผมอยากให้กำหนด Technical Environment ให้เรียบร้อย เพื่อไม่ให้เสียเวลาเปลี่ยนเครื่องมือไปมาตลอดหลักสูตร

## **0.1 Technology Stack หลัก**

ผมแนะนำให้ใช้ Stack ดังนี้

|ส่วน|เทคโนโลยี|เหตุผล|
|---|---|---|
|AI Language|Python|Ecosystem ด้าน AI/ML|
|Numerical Computing|NumPy|คำนวณข้อมูล|
|Data Processing|Pandas|จัดการ Dataset|
|Machine Learning|Scikit-learn|ML Fundamentals|
|Deep Learning|PyTorch|Neural Networks|
|LLM Integration|Provider APIs|เชื่อมต่อ Model|
|Schema Validation|Pydantic|ตรวจสอบข้อมูล|
|API|FastAPI|สร้าง AI Service|
|Agent Framework|LangGraph|Agent Orchestration|
|Agent Protocol|MCP|Tool Integration|
|Database|PostgreSQL + pgvector|Application และ Vector Search|
|Queue|RabbitMQ|Background Execution|
|Evaluation|Custom Python + Ragas|วัดคุณภาพ AI|
|Observability|Langfuse + OpenTelemetry|Tracing และ Monitoring|
|Infrastructure|Docker|Deployment|

ไม่จำเป็นต้องใช้ทุกตัวตั้งแต่เดือนแรก

แนวทางที่ผมแนะนำคือใช้ Python เป็นภาษาในการพัฒนา AI Runtime และใช้ TypeScript/Vue เป็น Frontend หรือ Product Backend ต่อไปได้ คุณไม่จำเป็นต้องทิ้ง Stack ที่ถนัดอยู่แล้ว

## **0.2 ตรวจพื้นฐานก่อนเริ่ม**

ใช้รายการนี้ตรวจว่ามีพื้นฐานเพียงพอหรือยัง

|ความรู้|สิ่งที่ควรทำได้|
|---|---|
|Python|เขียน Function, Class, Exception, Module|
|Git|Branch, Commit, Rebase, Merge|
|SQL|Join, Group By, Index, Transaction|
|HTTP|Request, Response, Status Code|
|API|Authentication, Validation, Error Handling|
|Docker|สร้าง Image และ Compose Services|
|Mathematics|Vector, Matrix, Probability|
|Testing|Unit Test และ Integration Test|

ไม่ต้องเก่งทุกข้อ แต่ควรเขียน Python ได้คล่องพอที่จะใช้เป็นเครื่องมือหลักในการทดลอง

# **Phase 1: AI & Machine Learning Foundations**

เดือน 1–2

เป้าหมายของ Phase นี้คือสร้างความเข้าใจว่า Machine Learning และ LLM ทำงานอย่างไร

อย่าข้ามไปเรียน Agent ทันที เพราะถ้าไม่เข้าใจ Model เราจะวิเคราะห์ข้อผิดพลาดของ AI ได้ยาก

## **Group 01: Python for AI Engineering**

**ระยะเวลา:** สัปดาห์ 1–2

### **Lesson 1.1 Python for Data & AI**

หัวข้อ:

- Python Data Types
    
- List / Tuple / Dictionary / Set
    
- List Comprehension
    
- Functions และ Lambda
    
- Modules และ Packages
    
- Exception Handling
    
- Type Hints
    
- Decorators พื้นฐาน
    
- Iterators และ Generators
    
- Context Managers
    

ฝึก:

- อ่านไฟล์ CSV และ JSON
    
- ประมวลผลข้อมูล
    
- สร้าง Data Transformation Functions
    
- จัดการ Exception
    
- เขียน Unit Tests ด้วย Pytest
    

### **Lesson 1.2 Numerical Computing**

หัวข้อ:

- NumPy Arrays
    
- Array Dimensions
    
- Shape และ Reshape
    
- Broadcasting
    
- Vectorization
    
- Matrix Operations
    
- Dot Product
    
- Matrix Multiplication
    
- Indexing และ Slicing
    

สิ่งที่ต้องเข้าใจ:

Vector และ Matrix ไม่ใช่แค่รูปแบบจัดเก็บข้อมูล แต่เป็นโครงสร้างพื้นฐานที่ Neural Network ใช้ประมวลผล

ตัวอย่างเช่น

\[ y = Wx+b \]

โดย \(x\) เป็น Input Vector, \(W\) เป็น Weight Matrix และ \(b\) เป็น Bias

ฝึก:

- สร้าง Matrix Operations
    
- ทดลอง Dot Product
    
- สร้าง Linear Transformation ด้วย NumPy
    

### **Lesson 1.3 Data Processing**

หัวข้อ:

- Pandas DataFrame
    
- Data Cleaning
    
- Missing Values
    
- Duplicate Data
    
- Data Normalization
    
- Data Encoding
    
- Data Filtering
    
- Data Aggregation
    
- Exploratory Data Analysis
    

**Assignment 01**

รับ Dataset ที่ยังไม่สะอาด แล้วสร้าง Data Pipeline ที่สามารถทำความสะอาดข้อมูล ตรวจสอบคุณภาพ และส่งออก Dataset ที่พร้อมนำไป Train ได้

Deliverables: Python Scripts, Dataset Report, Unit Tests

## **Group 02: Mathematics for Machine Learning**

**ระยะเวลา:** สัปดาห์ 3–4

ไม่จำเป็นต้องเรียนคณิตศาสตร์ระดับปริญญาเอก แต่ต้องเข้าใจสิ่งที่อยู่เบื้องหลังการ Train Model

### **Lesson 2.1 Linear Algebra**

- Scalars
    
- Vectors
    
- Matrices
    
- Tensor
    
- Vector Addition
    
- Dot Product
    
- Matrix Multiplication
    
- Transpose
    
- Norm
    
- Eigenvalues และ Eigenvectors ในระดับแนวคิด
    

### **Lesson 2.2 Calculus**

- Function
    
- Limit
    
- Derivative
    
- Partial Derivatives
    
- Chain Rule
    
- Gradient
    
- Gradient Descent
    

### **Lesson 2.3 Probability & Statistics**

- Probability
    
- Conditional Probability
    
- Bayes' Theorem
    
- Random Variables
    
- Probability Distribution
    
- Expected Value
    
- Variance
    
- Standard Deviation
    
- Sampling
    
- Correlation
    
- Confidence Intervals
    

### **Lesson 2.4 Optimization**

- Loss Function
    
- Gradient Descent
    
- Learning Rate
    
- Batch Gradient Descent
    
- Stochastic Gradient Descent
    
- Mini-batch Gradient Descent
    
- Adam Optimizer
    

**Assignment 02**

สร้าง Linear Regression ด้วย NumPy โดยไม่ใช้ Scikit-learn

ต้องสามารถ:

1. คำนวณ Prediction
    
2. คำนวณ Loss
    
3. คำนวณ Gradient
    
4. ปรับ Weights
    
5. แสดง Loss Curve
    
6. วิเคราะห์ผลของ Learning Rate
    

เกณฑ์ผ่าน: อธิบายได้ว่า Model เรียนรู้จากข้อมูลอย่างไร และเหตุใด Loss จึงลดลงหรือไม่ลดลง

## **Group 03: Machine Learning Fundamentals**

**ระยะเวลา:** สัปดาห์ 5–6

### **Lesson 3.1 Introduction to ML**

- Machine Learning คืออะไร
    
- AI vs ML vs Deep Learning
    
- Supervised Learning
    
- Unsupervised Learning
    
- Classification
    
- Regression
    
- Clustering
    
- Feature Engineering
    
- Training / Validation / Test Sets
    

### **Lesson 3.2 ML Algorithms**

เรียนรู้แนวคิดและทดลองใช้:

- Linear Regression
    
- Logistic Regression
    
- Decision Tree
    
- Random Forest
    
- Gradient Boosting
    
- K-Nearest Neighbors
    
- Support Vector Machine
    
- K-Means Clustering
    

ไม่จำเป็นต้อง Implement ทุก Algorithm เอง แต่ควรเข้าใจว่าแต่ละ Algorithm เหมาะกับปัญหาแบบไหน

### **Lesson 3.3 Model Evaluation**

- Confusion Matrix
    
- Accuracy
    
- Precision
    
- Recall
    
- F1-score
    
- ROC-AUC
    
- Precision-Recall Curve
    
- Cross-validation
    
- Overfitting
    
- Underfitting
    
- Bias-Variance Trade-off
    
- Data Leakage
    

ข้อผิดพลาดที่ต้องระวัง คือการนำข้อมูลชุดเดียวกันไปใช้ทั้ง Train และ Test เพราะจะทำให้คะแนนดูดีเกินจริง และไม่สะท้อนความสามารถในการทำนายข้อมูลใหม่

scikit-learn 1.10.0 documentation

### **Lesson 3.4 Experimentation**

- Baseline Model
    
- Hyperparameter Tuning
    
- Grid Search
    
- Random Search
    
- Error Analysis
    
- Experiment Tracking
    

**Assignment 03**

สร้าง Classification System สำหรับจำแนกข้อมูล

สิ่งที่ต้องส่ง:

- Dataset Analysis
    
- Baseline Model
    
- Model Comparison
    
- Evaluation Report
    
- Error Analysis
    
- Reproducible Training Script
    

## **Group 04: Deep Learning & Neural Networks**

**ระยะเวลา:** สัปดาห์ 7–8

### **Lesson 4.1 Neural Network**

- Perceptron
    
- Neuron
    
- Input Layer
    
- Hidden Layer
    
- Output Layer
    
- Weight และ Bias
    
- Activation Functions
    
- Sigmoid
    
- ReLU
    
- Softmax
    

### **Lesson 4.2 Neural Network Training**

- Forward Propagation
    
- Loss Calculation
    
- Backpropagation
    
- Computational Graph
    
- Autograd
    
- Optimizers
    
- Batch Training
    
- Epoch
    
- Learning Rate Scheduling
    

### **Lesson 4.3 PyTorch**

- Tensor
    
- Tensor Shape
    
- Dataset
    
- DataLoader
    
- `nn.Module`
    
- `forward()`
    
- Loss Functions
    
- Optimizers
    
- Autograd
    
- Training Loop
    
- Model Checkpoint
    
- Model Inference
    

### **Lesson 4.4 Deep Learning Experiment**

ทดลอง:

- เปลี่ยน Architecture
    
- เปลี่ยน Activation Function
    
- เปลี่ยน Optimizer
    
- ปรับ Learning Rate
    
- เปรียบเทียบ Batch Size
    
- ตรวจ Overfitting
    

**Portfolio Mini Project:** สร้าง Neural Network ด้วย PyTorch สำหรับ Classification พร้อมเปรียบเทียบประสิทธิภาพกับ ML Model ที่ทำไว้ก่อนหน้านี้

แหล่งเรียนหลักคือ [PyTorch Tutorials](https://docs.pytorch.org/tutorials/intro?utm_source=chatgpt.com) ซึ่งครอบคลุม Tensor, DataLoader, Model Building, Autograd และ Optimization Loop

PyTorch Tutorials 2.16.0+cu132 documentation

## **Group 05: LLM Fundamentals**

Core Knowledge

**ระยะเวลา:** เดือน 2 ช่วงท้าย

นี่เป็นกลุ่มที่อยากให้ลงลึกที่สุดใน Foundation

### **Lesson 5.1 NLP Fundamentals**

- Natural Language Processing
    
- Text Representation
    
- Bag of Words
    
- TF-IDF
    
- Word2Vec
    
- Word Embedding
    
- Contextual Embedding
    
- Semantic Similarity
    

### **Lesson 5.2 Tokenization**

- Token
    
- Token ID
    
- Vocabulary
    
- Character-level Tokenization
    
- Word-level Tokenization
    
- Subword Tokenization
    
- Byte Pair Encoding (BPE)
    
- Special Tokens
    
- Chat Templates
    

ฝึก Tokenize ประโยคและตรวจว่าข้อความเดียวกันสามารถใช้จำนวน Token แตกต่างกันตาม Tokenizer ได้อย่างไร

### **Lesson 5.3 Transformer Architecture**

- Sequence Modeling
    
- RNN และ LSTM ในระดับแนวคิด
    
- Attention Mechanism
    
- Query / Key / Value
    
- Scaled Dot-Product Attention
    
- Multi-Head Attention
    
- Positional Encoding
    
- Layer Normalization
    
- Residual Connections
    
- Feed Forward Network
    
- Transformer Encoder
    
- Transformer Decoder
    
- Causal Masking
    

ความสัมพันธ์หลักของ Attention คือ

\[ Attention(Q,K,V) = softmax\left(\frac{QK^T}{\sqrt{d_k}}\right)V \]

ต้องเข้าใจว่า Query ใช้ค้นหาสิ่งที่เกี่ยวข้อง, Key เป็นตัวแทนสำหรับเปรียบเทียบ และ Value เป็นข้อมูลที่นำมาประกอบผลลัพธ์

### **Lesson 5.4 LLM Training & Inference**

- Next Token Prediction
    
- Autoregressive Generation
    
- Pre-training
    
- Supervised Fine-tuning
    
- Instruction Tuning
    
- RLHF
    
- DPO
    
- Temperature
    
- Top-K
    
- Top-P
    
- Greedy Decoding
    
- Beam Search
    
- Context Window
    
- KV Cache
    
- Prefill และ Decode
    

### **Lesson 5.5 Model Landscape**

ทำความเข้าใจความแตกต่างระหว่าง:

- Open-weight Models
    
- Proprietary Models
    
- Base Models
    
- Instruct Models
    
- Reasoning Models
    
- Embedding Models
    
- Reranking Models
    
- Multimodal Models
    

**Assignment 05: Mini Transformer**

สร้าง Mini Transformer โดยใช้ PyTorch

ขอบเขต:

- Tokenizer แบบง่าย
    
- Token Embedding
    
- Positional Information
    
- Self-Attention
    
- Transformer Block
    
- Language Modeling Head
    
- Training Loop
    
- Text Generation
    

ไม่จำเป็นต้องสร้างโมเดลขนาดใหญ่ จุดประสงค์คือเข้าใจกลไก

สำหรับผู้ที่ต้องการลงลึกเพิ่ม ให้ใช้ [Stanford CS336: Language Modeling from Scratch](https://web.stanford.edu/class/cs336/?utm_source=chatgpt.com) เป็นหลักสูตรเสริม โดยมีทั้งการสร้าง Transformer, การ Train, Data Processing, Optimization และ Evaluation

Language Modeling from Scratch (2025)+1

# **Phase 2: LLM Application Engineering**

เดือน 3–4

เมื่อเข้าใจพื้นฐาน Model แล้ว เราจะเริ่มสร้าง Software ที่ใช้ LLM จริง

## **Group 06: LLM Application Development**

**ระยะเวลา:** สัปดาห์ 9–10

### **Lesson 6.1 LLM API Fundamentals**

- Model API
    
- Chat Completion Concepts
    
- Messages
    
- System / Developer / User Instructions
    
- Input / Output Tokens
    
- Max Output Tokens
    
- Temperature
    
- Streaming
    
- API Rate Limits
    
- Context Limits
    

### **Lesson 6.2 Prompt Engineering**

- Instruction Design
    
- Contextual Prompting
    
- Few-shot Prompting
    
- Zero-shot Prompting
    
- Role and Task Separation
    
- Output Constraints
    
- Prompt Decomposition
    
- Prompt Templates
    
- Prompt Versioning
    

### **Lesson 6.3 Structured Output**

- JSON Output
    
- JSON Schema
    
- Pydantic Models
    
- Schema Validation
    
- Enum Constraints
    
- Nested Objects
    
- Parsing Errors
    
- Validation Retry
    

ต้องเข้าใจว่า Structured Output ที่ Model สร้างได้ ไม่ได้แปลว่า Business Logic ถูกต้องเสมอไป จึงต้องมี Validation อีกชั้นหนึ่ง

### **Lesson 6.4 Production API Integration**

- Provider Abstraction
    
- Model Configuration
    
- API Key Management
    
- Retry Strategy
    
- Timeout
    
- Rate Limiting
    
- Error Handling
    
- Streaming Response
    
- Token Counting
    
- Cost Estimation
    
- Fallback Model
    

**Assignment 06**

สร้าง LLM Application ที่ทำหน้าที่จัดประเภทและสรุปข้อมูลจากข้อความ

ระบบต้อง:

- รองรับ Structured Output
    
- Validate ข้อมูลด้วย Pydantic
    
- จัดการ Model Failure
    
- รองรับ Streaming
    
- บันทึก Token Usage
    
- เปรียบเทียบ Model 2 รุ่น
    
- เก็บ Prompt Version
    

## **Group 07: Context Engineering**

**ระยะเวลา:** สัปดาห์ 11–12

นี่เป็นด้านที่ผมอยากให้เป็นความเชี่ยวชาญรองของคุณ

### **Lesson 7.1 Context Fundamentals**

- Context Window
    
- Context Budget
    
- Token Budget
    
- Context Construction
    
- Context Prioritization
    
- Context Relevance
    
- Context Quality
    

### **Lesson 7.2 Context Assembly**

- System Instructions
    
- User Input
    
- Conversation History
    
- Retrieved Documents
    
- Tool Definitions
    
- Agent State
    
- External Information
    

เข้าใจว่า Context แต่ละชนิดมีความสำคัญและอายุการใช้งานต่างกัน

### **Lesson 7.3 Context Management**

- Context Compression
    
- Summarization
    
- Conversation Trimming
    
- Context Selection
    
- Context Isolation
    
- Dynamic Retrieval
    
- Context Caching
    

### **Lesson 7.4 Memory Architecture**

- Short-term Memory
    
- Long-term Memory
    
- Episodic Memory
    
- Semantic Memory
    
- Procedural Memory
    
- Memory Retrieval
    
- Memory Update
    
- Memory Consolidation
    
- Memory Decay
    

### **Lesson 7.5 Context Failure Modes**

- Context Rot
    
- Context Poisoning
    
- Information Overload
    
- Stale Context
    
- Conflicting Instructions
    
- Memory Contamination
    

**Assignment 07: Context Manager**

สร้าง Context Manager ที่รับข้อมูลจากหลายแหล่ง แล้วประกอบ Context ให้เหมาะกับ Task

ตัวอย่าง:

```
Task
  |
Context Collector
  |
Source Retrieval
  |
Relevance Scoring
  |
Token Budget Manager
  |
Context Assembly
  |
LLM
```

เกณฑ์ผ่าน:

- จำกัด Token Budget ได้
    
- เก็บ Source Provenance
    
- ป้องกันข้อมูลเก่าที่ขัดแย้งกับข้อมูลใหม่
    
- แยกข้อมูลระหว่าง User และ Session ได้
    
- เปรียบเทียบคุณภาพเมื่อใช้ Context ต่างกันได้
    

## **Group 08: RAG Engineering**

**ระยะเวลา:** เดือน 4

จุดประสงค์คือให้ AI สามารถตอบคำถามจากข้อมูลภายนอกได้อย่างมีหลักฐาน ไม่ใช่อาศัยความรู้ที่อยู่ใน Model อย่างเดียว

### **Lesson 8.1 RAG Fundamentals**

- Retrieval Augmented Generation คืออะไร
    
- RAG Architecture
    
- Retrieval vs Generation
    
- Knowledge Base
    
- Document Ingestion
    
- Document Parsing
    
- Metadata Extraction
    
- Document Chunking
    

### **Lesson 8.2 Embedding Engineering**

- Embedding Models
    
- Dense Embedding
    
- Sparse Embedding
    
- Vector Representation
    
- Cosine Similarity
    
- Euclidean Distance
    
- Dot Product Similarity
    
- Embedding Dimensions
    
- Embedding Model Selection
    

### **Lesson 8.3 Vector Database**

- Vector Index
    
- Similarity Search
    
- Approximate Nearest Neighbors
    
- HNSW
    
- IVFFlat
    
- Metadata Filtering
    
- Vector Database Indexing
    
- PostgreSQL + pgvector
    

### **Lesson 8.4 Retrieval Strategies**

- Top-K Retrieval
    
- Dense Retrieval
    
- Sparse Retrieval
    
- BM25
    
- Hybrid Search
    
- Query Expansion
    
- Multi-Query Retrieval
    
- Metadata Filtering
    
- Reranking
    
- Cross-Encoder
    
- Parent-Child Retrieval
    
- Contextual Retrieval
    

### **Lesson 8.5 Advanced RAG**

- Query Transformation
    
- HyDE
    
- Sentence Window Retrieval
    
- Recursive Retrieval
    
- GraphRAG
    
- Knowledge Graph Retrieval
    
- Multimodal RAG
    
- Agentic RAG
    

### **Lesson 8.6 RAG Evaluation**

- Recall@K
    
- Precision@K
    
- Mean Reciprocal Rank (MRR)
    
- nDCG
    
- Context Precision
    
- Context Recall
    
- Faithfulness
    
- Answer Relevance
    
- Citation Accuracy
    

ไม่ควรใช้คะแนนเดียวตัดสิน RAG ทั้งระบบ เพราะปัญหา Retrieval และ Generation เป็นคนละส่วน ต้องแยกประเมิน

**Portfolio Project 01: Advanced Knowledge Retrieval System**

[System Design Deep Dive: How to Design an Enterprise RAG Assistant (like NotionAI)](https://images.openai.com/static-rsc-4/BovIN4JyiGfnORARB9L50hh2q1z8QXXCiB-kHbFgu5Xb6Kt4BEADx6OgBmN1xz3OwOdkE7VhU4fbcR9_lc0M4-YNCDGdUmI995snP5iqwcIEkaVQvGL1KdoXL0zvr7IT9VZ2VzawLEqbaM7ZSJmgCx6vt6l08cdLLuAdCRWiF0o?purpose=inline)

[linkedin.com](https://www.linkedin.com/pulse/system-design-deep-dive-how-enterprise-rag-assistant-like-chaskar-guysc?utm_source=chatgpt.com)

สร้าง Knowledge System ที่รองรับเอกสารหลายประเภท และสามารถตอบคำถามพร้อมแสดงที่มา

Architecture:

```
Documents
    |
Ingestion Pipeline
    |
Parsing & Cleaning
    |
Chunking
    |
Embedding
    |
Vector Database
    |
Hybrid Retrieval
    |
Reranking
    |
Context Construction
    |
LLM Generation
    |
Answer + Citations
```

ฟีเจอร์ที่ต้องมี:

- Upload Documents
    
- Document Versioning
    
- Metadata Management
    
- Multiple Retrieval Strategies
    
- Reranking
    
- Source Citation
    
- Evaluation Dashboard
    
- Feedback Collection
    

**เกณฑ์ผ่าน:**

1. สามารถสร้าง Dataset สำหรับทดสอบ Retrieval ได้
    
2. เปรียบเทียบ Retrieval Strategy อย่างน้อย 3 แบบ
    
3. วิเคราะห์ Recall@K และ MRR ได้
    
4. ตรวจสอบได้ว่าคำตอบอ้างอิงเอกสารส่วนไหน
    
5. ระบุ Failure Case ของระบบได้
    

# **Phase 3: AI Evaluation & Quality Engineering**

เดือน 5–6

ผมตั้งใจให้ Evaluation มาก่อน Agent Engineering แบบเต็มตัว เพราะเมื่อเริ่มสร้าง Agent ที่มีหลายขั้นตอน เราต้องมีวิธีวัดคุณภาพตั้งแต่แรก

## **Group 09: AI Evaluation Engineering**

Specialization Priority 1

**ระยะเวลา:** เดือน 5

### **Lesson 9.1 Evaluation Fundamentals**

- AI Evaluation คืออะไร
    
- Offline Evaluation
    
- Online Evaluation
    
- Model Evaluation
    
- Application Evaluation
    
- System Evaluation
    
- Component-level Evaluation
    
- End-to-end Evaluation
    
- Evaluation Dataset
    
- Ground Truth
    

ต้องแยกความแตกต่างระหว่างการวัดว่า Model ทำงานดี และการวัดว่าผู้ใช้ได้รับผลลัพธ์ที่ต้องการหรือไม่

### **Lesson 9.2 Dataset Engineering**

- Evaluation Dataset Design
    
- Golden Dataset
    
- Test Case Generation
    
- Data Labeling
    
- Annotation Guidelines
    
- Dataset Versioning
    
- Data Deduplication
    
- Dataset Coverage
    
- Edge Cases
    
- Adversarial Examples
    

### **Lesson 9.3 Traditional Evaluation Metrics**

ศึกษา Metric ที่ใช้กับงานแต่ละประเภท

|ประเภทงาน|Metrics|
|---|---|
|Classification|Accuracy, Precision, Recall, F1|
|Retrieval|Recall@K, MRR, nDCG|
|Generation|Exact Match, Semantic Similarity|
|RAG|Faithfulness, Context Precision|
|Agent|Task Success, Tool Accuracy|
|Classification of Risk|Precision, Recall, False Positive Rate|

อย่านำ F1 ของ Classification ไปใช้วัดคุณภาพคำตอบ LLM โดยตรง เพราะสิ่งที่วัดเป็นคนละลักษณะ

### **Lesson 9.4 LLM-as-a-Judge**

- LLM-based Evaluator
    
- Evaluation Rubrics
    
- Scoring Criteria
    
- Pointwise Evaluation
    
- Pairwise Comparison
    
- Reference-based Evaluation
    
- Reference-free Evaluation
    
- Judge Calibration
    
- Judge Bias
    
- Position Bias
    
- Length Bias
    
- Inter-rater Reliability
    

สิ่งที่ต้องเข้าใจคือ Judge Model เองก็ผิดได้ จึงต้องมี Human Evaluation เพื่อสอบเทียบผลลัพธ์

### **Lesson 9.5 Evaluation Techniques**

- Blind Evaluation
    
- Human Evaluation
    
- A/B Testing
    
- Regression Evaluation
    
- Statistical Significance
    
- Confidence Interval
    
- Error Analysis
    
- Failure Categorization
    
- Evaluator Agreement
    

### **Lesson 9.6 Evaluation Pipeline**

- Dataset Registry
    
- Prompt Versioning
    
- Model Versioning
    
- Experiment Tracking
    
- Evaluation Runs
    
- Score Aggregation
    
- Report Generation
    
- CI Evaluation
    
- Quality Gates
    

**Assignment 09: Evaluation Framework**

สร้าง Framework ที่รับ Application หรือ Model หลายตัวเข้ามาทดสอบบน Dataset เดียวกัน

ตัวอย่าง:

```
Evaluation Dataset
       |
   Test Runner
       |
  +----+----+
  |         |
Model A   Model B
  |         |
Evaluator  Evaluator
  |         |
  +----+----+
       |
 Score Aggregation
       |
 Error Analysis
       |
 Comparison Report
```

เกณฑ์ผ่าน:

- ใช้ Dataset เดียวกันเปรียบเทียบ Model ได้
    
- บันทึก Model และ Prompt Version
    
- สามารถ Re-run การทดลองได้
    
- มี Human Review
    
- มี Regression Detection
    
- แสดงต้นทุนและ Latency ประกอบกับ Quality
    

แหล่งฝึกที่ดีคือ [DeepLearning.AI: Evaluating AI Agents](https://www.deeplearning.ai/courses/evaluating-ai-agents?utm_source=chatgpt.com) ซึ่งครอบคลุม Tracing, Evaluation Components, LLM-as-a-Judge และการทดลองปรับปรุง Agent

deeplearning.ai

## **Group 10: LLM Reliability Engineering**

**ระยะเวลา:** สัปดาห์แรกของเดือน 6

### **Lesson 10.1 Understanding AI Failures**

- Hallucination
    
- Unsupported Claims
    
- Incorrect Reasoning
    
- Instruction Following Failure
    
- Context Misinterpretation
    
- Retrieval Failure
    
- Tool Failure
    
- Output Format Failure
    

### **Lesson 10.2 Reliability Patterns**

- Input Validation
    
- Output Validation
    
- Structured Constraints
    
- Retry Strategy
    
- Fallback Model
    
- Circuit Breaker
    
- Timeout
    
- Rate Limiting
    
- Graceful Degradation
    
- Dead Letter Queue
    

### **Lesson 10.3 Uncertainty Handling**

- Model Confidence
    
- Predictive Confidence
    
- Confidence Calibration
    
- Uncertainty Estimation
    
- Abstention
    
- Selective Prediction
    
- Human Escalation
    

ต้องไม่สับสนระหว่างคะแนนที่ Model บอกเองว่ามั่นใจกับความน่าจะเป็นที่ Model ตอบถูกจริง

### **Lesson 10.4 Deterministic Control**

- Rule-based Validation
    
- State Validation
    
- Business Rules
    
- Policy Enforcement
    
- Schema Constraints
    
- Deterministic Workflow
    
- LLM Decision Boundary
    

**Assignment 10**

สร้าง Reliability Layer ที่อยู่ระหว่าง AI Model และ Application

ตัวอย่าง:

```
LLM Response
     |
Schema Validator
     |
Business Rule Validator
     |
Evidence Validator
     |
Policy Checker
     |
Approved / Rejected
```

ต้องทดสอบว่าระบบรับมือกับ Output ที่ผิดพลาดและไม่สามารถตรวจสอบได้อย่างไร

# **Phase 4: Agent Engineering**

เดือน 6–8

นี่เป็น Specialization หลักของคุณ

## **Group 11: Agent Fundamentals**

**ระยะเวลา:** สัปดาห์ที่ 2–4 ของเดือน 6

### **Lesson 11.1 Agent Fundamentals**

- What is an AI Agent?
    
- LLM vs Workflow vs Agent
    
- Agent Components
    
- Agent Loop
    
- Environment
    
- Observation
    
- Action
    
- Feedback Loop
    
- Tool Integration
    

### **Lesson 11.2 Agent Reasoning Patterns**

- ReAct
    
- Plan-and-Execute
    
- Reflection
    
- Self-Correction
    
- Task Decomposition
    
- Chain of Actions
    
- Routing
    
- Tool Selection
    

### **Lesson 11.3 Tool Calling**

- Function Calling
    
- Tool Schema
    
- Tool Discovery
    
- Tool Selection
    
- Tool Arguments
    
- Tool Results
    
- Tool Execution
    
- Tool Errors
    
- Tool Validation
    

### **Lesson 11.4 Planning**

- Task Planning
    
- Subtask Generation
    
- Dependency Graph
    
- Execution Order
    
- Planning Constraints
    
- Plan Revision
    
- Stop Conditions
    

### **Lesson 11.5 Agent Control**

- Maximum Iterations
    
- Token Budget
    
- Time Budget
    
- Tool Budget
    
- Stop Condition
    
- Loop Detection
    
- Task Completion Criteria
    

**Assignment 11: Basic Tool-Using Agent**

สร้าง Agent ที่เลือกใช้ Tools เพื่อแก้ปัญหา โดยกำหนด Tool ให้ชัดเจนและต้องมีการตรวจสอบผลลัพธ์ก่อนส่งกลับ

## **Group 12: Agent Architecture & Runtime**

Specialization Priority 2

**ระยะเวลา:** เดือน 7

### **Lesson 12.1 Agent Architecture**

- Single Agent Architecture
    
- Workflow-based Agent
    
- Stateful Agent
    
- Graph-based Agent
    
- Hierarchical Agent
    
- Supervisor Pattern
    
- Router Pattern
    
- Handoff Pattern
    
- Parallel Agent
    
- Multi-Agent Architecture
    

### **Lesson 12.2 State Management**

- Agent State
    
- Task State
    
- Execution State
    
- Session State
    
- State Transition
    
- State Persistence
    
- Checkpointing
    
- Resume
    
- State Versioning
    

### **Lesson 12.3 Agent Orchestration**

- Sequential Execution
    
- Parallel Execution
    
- Conditional Branching
    
- Dynamic Routing
    
- Agent Delegation
    
- Sub-agent Management
    
- Task Dependency
    
- Workflow Scheduling
    

### **Lesson 12.4 Long-running Agents**

- Durable Execution
    
- Checkpoint
    
- Resume After Failure
    
- Background Tasks
    
- Human Approval
    
- Interrupt and Continue
    
- Async Execution
    
- Cancellation
    

### **Lesson 12.5 Agent Frameworks**

เรียนหลักการก่อน แล้วค่อยลงมือใช้ Framework

|Framework|สิ่งที่ควรศึกษา|
|---|---|
|LangGraph|Stateful Graph Orchestration|
|OpenAI Agents SDK|Agents, Tools, Handoffs, Guardrails|
|PydanticAI|Typed Agent Development|
|Hugging Face smolagents|Lightweight Agent Design|

สำหรับคุณ ผมแนะนำให้ใช้ **LangGraph เป็น Framework หลักในช่วงทดลอง Runtime** เพราะเน้น State, Persistence, Streaming และ Human-in-the-loop ส่วน OpenAI Agents SDK ใช้ศึกษาเปรียบเทียบแนวทาง Agent แบบมี Primitives น้อยกว่า

GitHub+2

ไม่ต้องเรียนทั้งสี่ Framework ในเชิงลึก

### **Lesson 12.6 Agent Memory**

- Conversation Memory
    
- Working Memory
    
- Long-term Memory
    
- Shared Memory
    
- Episodic Memory
    
- Semantic Memory
    
- Memory Retrieval
    
- Memory Update
    
- Memory Consistency
    
- Memory Permissions
    

**Assignment 12: Agent Runtime**

ออกแบบ Runtime ที่รองรับ:

- Task Creation
    
- Task Execution
    
- Agent State
    
- Tool Execution
    
- Checkpoint
    
- Resume
    
- Failure Handling
    
- Human Approval
    
- Execution History
    

## **Group 13: MCP & Tool Ecosystem**

**ระยะเวลา:** เดือน 8 ช่วงแรก

นี่คือการต่อยอดจากความรู้ Blender MCP ของคุณ

### **Lesson 13.1 MCP Fundamentals**

- What is MCP?
    
- MCP Architecture
    
- MCP Client
    
- MCP Server
    
- Host
    
- JSON-RPC
    
- Protocol Lifecycle
    
- Capability Negotiation
    
- Transport
    

### **Lesson 13.2 MCP Server Features**

- Tools
    
- Resources
    
- Prompts
    
- Tool Discovery
    
- Resource Templates
    
- Tool Schemas
    
- Notifications
    
- Session Handling
    

### **Lesson 13.3 MCP Integration**

- Client Implementation
    
- Server Implementation
    
- Remote MCP
    
- Local MCP
    
- HTTP Transport
    
- Authentication
    
- Authorization
    
- Error Responses
    
- Connection Management
    

### **Lesson 13.4 MCP Security**

- Permission Boundaries
    
- Tool Authorization
    
- Resource Access Control
    
- Credential Management
    
- Trust Boundaries
    
- Audit Logs
    
- Server Identity
    
- Tool Result Validation
    

MCP มีการปรับปรุง Specification อย่างต่อเนื่อง ณ วันที่ 18 ธันวาคม 2026 เอกสารทางการที่ค้นพบมี Specification รุ่น 2026-07-28 ซึ่งปรับปรุงเรื่อง Stateless Protocol Core, Authorization และ Extensions ดังนั้นควรยึด Specification ที่ประกาศใช้จริงในวันที่ Implement และระบุ Protocol Version ในเอกสารของโปรเจกต์

GitHub+1

### **Lesson 13.5 Tool Permission Architecture**

หัวข้อนี้สำคัญมาก:

- Allow / Confirm / Block
    
- Read-only vs Write Operations
    
- Least Privilege
    
- Capability-based Security
    
- Execution Sandbox
    
- Tool Risk Classification
    
- Human Approval
    
- Audit Trail
    

**Assignment 13: MCP Tool Platform**

สร้าง MCP Platform ที่มี Server หลายตัว เช่น

```
Agent Runtime
      |
 MCP Client
      |
 Tool Registry
      |
 Permission Engine
      |
 +----+---------+
 |              |
MCP Server A  MCP Server B
 |              |
Service A     Service B
```

สร้าง Tools อย่างน้อย 3 ประเภท:

1. Read Tool
    
2. Write Tool
    
3. High-impact Tool ที่ต้องขออนุมัติ
    

เกณฑ์ผ่าน:

- Agent ไม่สามารถเรียก Tool ที่ไม่มีสิทธิ์
    
- ทุกการเรียก Tool มี Audit Log
    
- ตรวจสอบ Input และ Output ได้
    
- มีการจัดการ Timeout และ Failure
    
- มี Human Approval สำหรับการกระทำที่กำหนดไว้
    

## **Group 14: Multi-Agent Systems**

**ระยะเวลา:** เดือน 8 ช่วงท้าย

ไม่อยากให้เริ่มเรียน Multi-Agent ก่อน Single-Agent เพราะจะทำให้แยกไม่ออกว่าความซับซ้อนเกิดจากอะไร

### **Lesson 14.1 Multi-Agent Fundamentals**

- Agent Collaboration
    
- Agent Specialization
    
- Agent Delegation
    
- Agent Communication
    
- Shared Context
    
- Task Ownership
    

### **Lesson 14.2 Multi-Agent Patterns**

- Supervisor
    
- Hierarchical
    
- Peer-to-peer
    
- Pipeline
    
- Parallel Execution
    
- Debate / Review Pattern
    
- Planner-Executor
    
- Researcher-Reviewer
    

### **Lesson 14.3 Coordination**

- Agent Handoff
    
- Shared State
    
- Message Passing
    
- Task Dependency
    
- Conflict Resolution
    
- Deadlock
    
- Duplicate Work
    
- Consensus Strategies
    

### **Lesson 14.4 Multi-Agent Evaluation**

- Subtask Completion
    
- Handoff Accuracy
    
- Agent Contribution
    
- Coordination Overhead
    
- Total Latency
    
- Total Cost
    
- End-to-end Success
    

**Assignment 14**

สร้าง Multi-Agent System ที่มี Planner, Researcher และ Reviewer

ทดสอบเปรียบเทียบกับ Single-Agent ที่ได้รับ Task เดียวกัน โดยวัด Quality, Latency และ Cost เพื่อพิสูจน์ว่าการใช้หลาย Agent มีประโยชน์จริงหรือไม่

# **Phase 5: Production AI Engineering**

เดือน 9–10

ช่วงนี้เราจะเปลี่ยนระบบที่ทำงานได้ในเครื่องของเราให้กลายเป็นระบบที่พร้อมใช้งานจริง

## **Group 15: AI Security Engineering**

**ระยะเวลา:** สัปดาห์แรกของเดือน 9

### **Lesson 15.1 AI Threat Landscape**

- OWASP Top 10 for LLM Applications
    
- Prompt Injection
    
- Indirect Prompt Injection
    
- Jailbreak
    
- Data Leakage
    
- Training Data Poisoning
    
- Model Denial of Service
    
- Insecure Output Handling
    
- Excessive Agency
    

### **Lesson 15.2 Agent Security**

- Tool Misuse
    
- Excessive Permissions
    
- Privilege Escalation
    
- Unauthorized Tool Execution
    
- Cross-user Data Leakage
    
- Agent Identity
    
- Agent Permission
    
- Tool Trust Boundary
    

### **Lesson 15.3 Application Security**

- Authentication
    
- Authorization
    
- API Security
    
- OAuth 2.0
    
- Role-based Access Control
    
- Secrets Management
    
- Input Sanitization
    
- Output Validation
    

### **Lesson 15.4 Security Testing**

- Threat Modeling
    
- Attack Surface Analysis
    
- Adversarial Testing
    
- Prompt Injection Testing
    
- Permission Testing
    
- Security Regression Testing
    
- Audit Logging
    

ผมแนะนำให้ศึกษา OWASP GenAI Security Project และเอกสารเกี่ยวกับ AI Threat Modeling โดยเฉพาะการกำหนด Trust Boundaries และขอบเขตการเข้าถึง Tools ของ Agent

OWASP Gen AI Security Project+1

**Assignment 15:** สร้าง Threat Model ให้ Agent Runtime ของตัวเอง ระบุ Asset, Threat, Trust Boundary, Attack Scenario และ Mitigation

## **Group 16: AI Observability & Monitoring**

Production Essential

**ระยะเวลา:** สัปดาห์ที่ 2 ของเดือน 9

### **Lesson 16.1 Observability Fundamentals**

- Observability vs Monitoring
    
- Logs
    
- Metrics
    
- Traces
    
- Distributed Tracing
    
- Correlation ID
    
- Span
    
- Trace Context
    
- Structured Logging
    

### **Lesson 16.2 LLM Observability**

- LLM Call Tracking
    
- Prompt Logging
    
- Model Version Tracking
    
- Token Usage
    
- Cost Tracking
    
- Latency Tracking
    
- Tool Call Tracing
    
- Agent Trajectory
    
- Evaluation Scores
    
- Error Attribution
    

### **Lesson 16.3 Agent Tracing**

ตัวอย่าง Trace:

```
Trace: Research Task
 |
 +-- Agent Planning
 |
 +-- Tool Selection
 |     |
 |     +-- MCP Search
 |
 +-- Context Construction
 |
 +-- LLM Generation
 |
 +-- Result Verification
 |
 +-- Final Response
```

### **Lesson 16.4 Monitoring**

- Request Count
    
- Success Rate
    
- Error Rate
    
- P50 / P95 / P99 Latency
    
- Token Usage
    
- Cost per Task
    
- Task Completion Rate
    
- Queue Length
    
- Timeout Rate
    
- Retry Rate
    

### **Lesson 16.5 Tools**

- Langfuse
    
- OpenTelemetry
    
- Prometheus
    
- Grafana
    
- Jaeger
    

ผมอยากให้คุณใช้ OpenTelemetry เป็นพื้นฐานกลางในการทำ Instrumentation เพราะรองรับ Traces, Metrics, Logs และมีแนวทางที่ไม่ผูกติดกับ Observability Vendor เจ้าเดียว

OpenTelemetry+1

**Assignment 16**

สร้าง AI Observability Dashboard ซึ่งสามารถย้อนดูแต่ละ Task ได้ตั้งแต่เริ่มจนจบ และตอบคำถามเหล่านี้ได้:

- Model ตัวไหนถูกเรียก?
    
- ใช้ Prompt Version ไหน?
    
- เรียก Tool อะไร?
    
- ใช้เวลาเท่าไร?
    
- ใช้ Token เท่าไร?
    
- เกิดข้อผิดพลาดตรงไหน?
    
- ผล Evaluation เป็นอย่างไร?
    

## **Group 17: AI Data Engineering**

**ระยะเวลา:** สัปดาห์ที่ 3 ของเดือน 9

### **Lesson 17.1 Data Pipeline**

- Data Ingestion
    
- ETL / ELT
    
- Data Transformation
    
- Batch Processing
    
- Stream Processing
    
- Data Validation
    
- Data Quality
    

### **Lesson 17.2 AI Dataset Engineering**

- Dataset Collection
    
- Annotation
    
- Synthetic Data
    
- Data Deduplication
    
- Data Filtering
    
- Dataset Versioning
    
- Dataset Splitting
    
- Dataset Metadata
    

### **Lesson 17.3 Data Provenance**

- Data Lineage
    
- Source Tracking
    
- Data Version
    
- Document Version
    
- Transformation History
    
- Evidence Traceability
    
- Data Freshness
    

### **Lesson 17.4 Embedding Pipeline**

- Embedding Generation
    
- Batch Embedding
    
- Embedding Storage
    
- Model Version Tracking
    
- Re-embedding
    
- Vector Index Update
    
- Retrieval Cache
    

### **Lesson 17.5 Data Governance**

- Data Access Control
    
- PII Detection
    
- Data Retention
    
- Data Deletion
    
- Tenant Isolation
    
- Data Privacy
    
- Dataset Permissions
    

**Assignment 17:** สร้าง Document Data Pipeline ที่รับเอกสารเข้ามา ทำความสะอาด แปลงเป็น Chunk สร้าง Embedding และจัดเก็บโดยมี Source และ Version Tracking ครบถ้วน

## **Group 18: LLMOps & AI Lifecycle Management**

**ระยะเวลา:** สัปดาห์ที่ 4 ของเดือน 9

LLMOps คือการนำแนวคิดการพัฒนาและดูแลระบบ Software มาประยุกต์กับระบบที่มี LLM เป็นส่วนประกอบ

### **Lesson 18.1 Model Lifecycle**

- Model Selection
    
- Model Evaluation
    
- Model Deployment
    
- Model Versioning
    
- Model Retirement
    
- Model Fallback
    

### **Lesson 18.2 Prompt Lifecycle**

- Prompt Registry
    
- Prompt Versioning
    
- Prompt Testing
    
- Prompt Evaluation
    
- Prompt Rollback
    
- Prompt Comparison
    

### **Lesson 18.3 Evaluation Lifecycle**

- Dataset Registry
    
- Evaluation Pipeline
    
- Automated Regression Test
    
- Quality Gate
    
- Release Approval
    
- Production Evaluation
    

### **Lesson 18.4 Production Feedback Loop**

```
Production Traffic
       |
Observability
       |
Collect Failures
       |
Human Review
       |
Dataset Update
       |
Evaluation
       |
Improve System
       |
New Release
```

### **Lesson 18.5 AI CI/CD**

- Unit Testing
    
- Integration Testing
    
- Prompt Testing
    
- Model Evaluation
    
- Security Testing
    
- Deployment Pipeline
    
- Rollback Strategy
    

**Assignment 18:** เมื่อมีการแก้ Prompt, Model หรือ Retrieval Strategy ระบบต้องเรียก Evaluation Pipeline และแจ้งเตือนเมื่อคุณภาพลดลงต่ำกว่าเกณฑ์ที่กำหนด

# **Group 19: Model Inference & Serving**

เดือน 10

ช่วงนี้จะทำให้เข้าใจว่าการให้บริการ Model มีต้นทุนและข้อจำกัดอย่างไร

ผมขอแบ่งเป็นสองระดับ

- Essential: เข้าใจการให้บริการ Model และประสิทธิภาพของระบบ
    
- Advanced: เข้าใจการ Optimize Inference และการ Self-host Model
    

### **Lesson 19.1 Model Serving Fundamentals**

- Model Training vs Inference
    
- Model Serving
    
- Inference API
    
- Request Lifecycle
    
- Streaming Inference
    
- Concurrent Requests
    
- Request Queue
    
- Model Loading
    
- Model Lifecycle
    

### **Lesson 19.2 Inference Performance**

- Time to First Token (TTFT)
    
- Time Per Output Token
    
- Throughput
    
- Tokens per Second
    
- Batch Size
    
- Concurrent Requests
    
- Latency Distribution
    
- Memory Consumption
    

### **Lesson 19.3 Inference Optimization**

- KV Cache
    
- Continuous Batching
    
- PagedAttention
    
- Quantization
    
- AWQ
    
- GPTQ
    
- GGUF
    
- Speculative Decoding
    
- Prefix Caching
    

### **Lesson 19.4 GPU Fundamentals**

- CPU vs GPU
    
- GPU Architecture
    
- CUDA Fundamentals
    
- GPU Memory
    
- VRAM
    
- Tensor Operations
    
- Memory Bottlenecks
    
- GPU Utilization
    

### **Lesson 19.5 Model Serving Tools**

- Hugging Face Transformers
    
- vLLM
    
- Ollama สำหรับ Local Experiment
    
- Hugging Face TGI
    
- OpenAI-compatible APIs
    

แนะนำให้ใช้เอกสาร [vLLM Production Metrics](https://docs.vllm.ai/en/stable/usage/metrics/?utm_source=chatgpt.com) และ [vLLM Per-Request Metrics](https://docs.vllm.ai/en/latest/features/per_request_metrics/?utm_source=chatgpt.com) เพื่อทำความเข้าใจ TTFT, Generation Time, Queue Time และ Throughput ซึ่งเป็นตัวชี้วัดสำคัญในการวิเคราะห์ Model Serving

vLLM+2

### **Lesson 19.6 Model Routing & Cost Optimization**

- Provider Routing
    
- Model Selection
    
- Small vs Large Models
    
- Task-based Routing
    
- Token Cost
    
- Cache Strategy
    
- Fallback
    
- Budget Management
    
- Rate Limiting
    

**Assignment 19: Inference Benchmark**

ทดลองให้ Model หลายตัวทำ Task เดียวกัน แล้วเปรียบเทียบ:

|Metric|สิ่งที่วัด|
|---|---|
|TTFT|เวลารอก่อน Token แรก|
|Output TPS|ความเร็วการสร้าง Token|
|Throughput|ปริมาณงานที่รองรับ|
|P95 Latency|เวลาตอบสนองในช่วง 95th percentile|
|VRAM|หน่วยความจำที่ใช้|
|Quality|คุณภาพผลลัพธ์|
|Cost|ต้นทุนต่อ Task|

คุณไม่จำเป็นต้อง Train Model ใหญ่เองเพื่อเป็น AI Engineer ด้าน Application แต่การเข้าใจ Inference จะช่วยให้ออกแบบระบบที่มีประสิทธิภาพมากขึ้น

# **Phase 6: Capstone & Career Preparation**

เดือน 11–12

ตอนนี้คุณมีความรู้ครบกลุ่มหลักแล้ว ต่อไปต้องแสดงให้เห็นว่าสามารถนำมารวมเป็นระบบจริงได้

## **Group 20: AI System Design**

**ระยะเวลา:** เดือน 11 สัปดาห์แรก

### **Lesson 20.1 AI Architecture**

- AI Application Architecture
    
- LLM Gateway
    
- Model Abstraction
    
- Prompt Registry
    
- RAG Architecture
    
- Agent Runtime
    
- Tool Registry
    
- Evaluation Service
    

### **Lesson 20.2 System Design**

- Monolithic vs Microservices
    
- Event-driven Architecture
    
- Async Processing
    
- Message Queue
    
- Database Design
    
- Caching
    
- Horizontal Scaling
    
- Load Balancing
    
- Multi-tenancy
    

### **Lesson 20.3 AI Workflow Design**

- Deterministic Workflow
    
- Agentic Workflow
    
- Human Approval Workflow
    
- Workflow Orchestration
    
- Error Handling
    
- Retry
    
- Checkpoint
    
- Recovery
    

### **Lesson 20.4 Cost & Performance Design**

- Cost Modeling
    
- Token Budget
    
- Latency Budget
    
- Throughput
    
- Concurrency
    
- Caching
    
- Model Routing
    
- Resource Allocation
    

**Assignment 20:** เขียน System Design Document ของระบบ AI ที่จะทำเป็น Capstone พร้อม Architecture Diagram, Data Flow, API Contract, Failure Scenarios และ Cost Estimate

## **Group 21: Capstone Project**

ผมแนะนำให้สร้างหนึ่งระบบใหญ่ที่รวมความรู้ทั้งหมด แทนการทำโปรเจกต์เล็ก ๆ ที่ไม่เชื่อมโยงกัน

Main Capstone

# **AI Workbench**

**An Evaluation-driven Agent Platform**

[Designing a Production-Grade AI Agent Platform | by Kanchan | Mar, 2026 | Medium](https://images.openai.com/static-rsc-4/Za5_E7GcEE3vBg4EZaY9UTnEISULlKKjDMUh_MJMgChazLCbVRjvaVct3CjwtZaSxlYOddVfwax4JQLKWM_kEPm7PhwaEYZhTNHuyV5voi8ipqeNupGPOa8ajEkb_srocuTBwhDFMzLPzDVQFJg9lL2k0fo1yut9-v800L6Ajkk?purpose=inline)

[medium.com](https://medium.com/%40kanchan2kewl/designing-a-production-grade-ai-agent-platform-057fb6f08893?utm_source=chatgpt.com)

แพลตฟอร์มสำหรับสร้าง Agent, เชื่อมต่อ Tools, จัดการ Context และตรวจสอบคุณภาพ AI

**Module 1: Model Gateway**

- รองรับ Model Providers หลายราย
    
- Model Configuration
    
- Routing
    
- Fallback
    
- Token และ Cost Tracking
    

**Module 2: Context Engine**

- Dynamic Context Assembly
    
- Memory
    
- RAG
    
- Token Budget
    
- Source Provenance
    

**Module 3: Agent Runtime**

- Planning
    
- Execution
    
- Tool Calling
    
- MCP
    
- State Management
    
- Checkpoint
    
- Human Approval
    

**Module 4: Evaluation Engine**

- Golden Dataset
    
- Test Runner
    
- Rule-based Evaluators
    
- LLM-as-a-Judge
    
- Human Evaluation
    
- Regression Tests
    

**Module 5: Observability**

- Execution Trace
    
- Agent Trajectory
    
- Latency
    
- Token Usage
    
- Cost
    
- Error Tracking
    

**Module 6: Security**

- Permission Management
    
- Tool Risk Classification
    
- Audit Trail
    
- Input/Output Validation
    
- Tenant Isolation
    

### **Capstone Implementation Plan**

|สัปดาห์|สิ่งที่ต้องทำ|
|---|---|
|1|Requirement และ Architecture|
|2|Database และ Model Gateway|
|3|Context Engine และ RAG|
|4|Agent Runtime|
|5|MCP และ Tool Permission|
|6|Evaluation Pipeline|
|7|Observability|
|8|Security และ Integration Test|
|9|Load Test และ Reliability Test|
|10|Deployment และ Documentation|

หมายเหตุ: ตารางนี้เป็นแผนสร้าง Capstone โดยใช้พื้นฐานจาก 11 เดือนก่อนหน้า ไม่ใช่การเรียนทุกอย่างใหม่ภายใน 10 สัปดาห์

### **Capstone Acceptance Criteria**

อยากให้กำหนดเกณฑ์ที่ตรวจสอบได้ตั้งแต่ต้น เช่น

|หมวด|Acceptance Criteria|
|---|---|
|Execution|ทุก Task มี State และ Execution History|
|Evaluation|ทุก Release ผ่าน Regression Suite|
|Retrieval|มี Retrieval Benchmark|
|Security|Tool ทุกตัวมี Permission|
|Observability|Trace ต่อเนื่องตั้งแต่ Request ถึง Result|
|Reliability|สามารถ Recover จาก Failure ที่กำหนดได้|
|Cost|มี Budget และ Cost Tracking|
|Documentation|Architecture, ADR และ API Docs ครบ|

อย่าตั้งตัวเลข Quality เช่น Accuracy 95% โดยไม่รู้ว่ามันมาจากไหน ให้เริ่มจาก Baseline และ Dataset จริง แล้วค่อยกำหนด Target ที่สมเหตุสมผล

## **Group 22: Professional Engineering & Portfolio**

**ระยะเวลา:** เดือน 12

### **Lesson 22.1 Software Quality**

- Clean Architecture
    
- Separation of Concerns
    
- SOLID Concepts
    
- Design Patterns
    
- Dependency Management
    
- Code Review
    
- Refactoring
    
- Test Coverage
    
- Integration Testing
    
- Contract Testing
    

### **Lesson 22.2 Technical Documentation**

- README
    
- Architecture Diagram
    
- C4 Model
    
- Sequence Diagram
    
- Data Flow Diagram
    
- API Documentation
    
- ADR
    
- Technical Specification
    
- Runbook
    
- Troubleshooting Guide
    

### **Lesson 22.3 Technical Communication**

- Explain Technical Decisions
    
- Explain Trade-offs
    
- Present Architecture
    
- Write Technical Reports
    
- English Documentation
    
- Technical Interview Communication
    

### **Lesson 22.4 Portfolio Engineering**

อยากให้มีผลงาน 3 ชิ้นที่แสดงทักษะแตกต่างกัน

[LLM Performance Dashboards: Metrics, Meanings, and Optimization](https://images.openai.com/static-rsc-4/s6q3rwHLxCHPrBIc3xIj7RlEhw97Vv9aosa8EVSJ4D_f9-Mf-8s3Bvklytzh0S9xyhc25MIif-iG8Cno4lWGCOcVBBlsPr2Ln99nTnrcfwSKYPj8vVdmof9VrMo51NnYazOiiMJnABEoCy1mfQ69B3kFGDCDpbNlgl3KoB1dTII?purpose=inline)

**Project A: LLM Evaluation Platform**

แสดงความสามารถด้าน Model Evaluation, Dataset Engineering, Experimentation และ Quality Assurance

[Visual Management for AI Agent Workflows: Making Invisible Intelligence Visible](https://images.openai.com/static-rsc-4/Fa2P8YCI-Tjc4HMYJlyhOcVVtQ_6uewtfeCLVlVKuVWgBg8qmmqsXWHMJBq0PGuoRQGwhIKdnRb__85ZCKzkgI08Y1HqXgUBIkFRb9UhhanEuojzZjFy1an4OahTDE3y00zUIj6WOLuVeRIInv6POf9BnQh0boUaca9MUTrFeUo?purpose=inline)

**Project B: Production Agent Runtime**

แสดงความสามารถด้าน Agent Architecture, MCP, State Management, Security และ Recovery

[Orchestrating large-scale document processing with AWS Step Functions and Amazon Bedrock batch inference | AWS Compute Blog](https://images.openai.com/static-rsc-4/t53RhxVkW3thGV8Q8L74Wzh5NQtQPxwFyvoKnBvzhC34PW24mHxbcHMyCvsHeA9ZEhXoLh2hw5g2c0378cei9yEeiEGaTjacL5saX5yioDwcDpA5-wZvg3ff9BerxWS24u59lQSLHQYOK52dNrBVslFFpIrpFDzosimwOUKchfE?purpose=inline)

**Project C: Advanced RAG System**

แสดงความสามารถด้าน Retrieval Engineering, Data Pipeline, Embedding และ Citation Quality

QuantFlow สามารถนำมาเป็น Case Study เพิ่มเติมด้าน AI Quality, Traceability และ Human-in-the-Loop ได้ด้วย แต่ควรเขียนระบุขอบเขตผลงานส่วนบุคคลของคุณให้ชัดเจน

# **3. ระบบการเรียนที่ต้องทำทุกสัปดาห์**

ผมอยากให้คุณใช้กระบวนการเรียนแบบเดียวกันทุก Group เพื่อไม่ให้กลายเป็นการอ่านเนื้อหาแล้วจำได้แค่ชั่วคราว

## **Weekly Learning Cycle**

## **6-Step Learning Loop**

1. **Understand**
    
    เรียนหลักการและทำความเข้าใจปัญหาที่เทคโนโลยีนั้นเข้ามาแก้
    
2. **Implement**
    
    ทดลองสร้างด้วยตัวเองอย่างน้อยหนึ่งครั้ง ไม่ Copy Tutorial ทั้งหมด
    
3. **Experiment**
    
    เปลี่ยน Parameter, Architecture หรือ Strategy แล้วเปรียบเทียบผล
    
4. **Verify**
    
    เขียน Test และตรวจว่าผลลัพธ์ตรงกับสมมติฐานหรือไม่
    
5. **Reflect & Revise**
    
    บันทึกสิ่งที่ผิดพลาด สาเหตุ และสิ่งที่ต้องปรับปรุง
    
6. **Document**
    
    สรุปเป็น Technical Notes ที่กลับมาอ่านและนำไปใช้ได้
    

## **ตารางเวลาต่อสัปดาห์**

ใช้ประมาณ 10–12 ชั่วโมง โดยไม่จำเป็นต้องเรียนทุกวัน

|กิจกรรม|เวลา|
|---|---|
|Theory & Fundamentals|2 ชม.|
|Documentation & Research|2 ชม.|
|Implementation|3 ชม.|
|Experiment & Testing|2 ชม.|
|Documentation & Reflection|1 ชม.|
|Project Development|1–2 ชม.|

เมื่อเป็นช่วง Capstone ให้เพิ่มเวลา Project Development โดยลดเวลาเรียนทฤษฎีที่ไม่เกี่ยวข้องกับงานลง