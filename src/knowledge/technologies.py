from knowledge.technology import Technology

TECHNOLOGIES = [

    # ==========================================================
    # Programming Languages
    # ==========================================================

    Technology("Java", ["java"]),
    Technology("Python", ["python"]),
    Technology("C", [" c "]),
    Technology("C++", ["c++", "cpp"]),
    Technology("C#", ["c#", "csharp"]),
    Technology("JavaScript", ["javascript", "js"]),
    Technology("TypeScript", ["typescript", "ts"]),
    Technology("Go", ["go", "golang"]),
    Technology("Rust", ["rust"]),
    Technology("Kotlin", ["kotlin"]),
    Technology("Scala", ["scala"]),
    Technology("PHP", ["php"]),
    Technology("Ruby", ["ruby"]),
    Technology("Swift", ["swift"]),
    Technology("Dart", ["dart"]),
    Technology("R", [" r "]),

    # ==========================================================
    # Java Ecosystem
    # ==========================================================

    Technology("Spring", ["spring"]),
    Technology("Spring Boot", ["spring boot", "springboot"]),
    Technology("Spring MVC", ["spring mvc"]),
    Technology("Spring Security", ["spring security"]),
    Technology("Spring Data JPA", ["spring data jpa"]),
    Technology("Hibernate", ["hibernate"]),
    Technology("JPA", ["jpa"]),
    Technology("JDBC", ["jdbc"]),
    Technology("Servlet", ["servlet"]),
    Technology("JSP", ["jsp"]),
    Technology("Maven", ["maven"]),
    Technology("Gradle", ["gradle"]),
    Technology("JUnit", ["junit"]),
    Technology("Mockito", ["mockito"]),
    Technology("Lombok", ["lombok"]),
    Technology("Jackson", ["jackson"]),
    Technology("Slf4j", ["slf4j"]),
    Technology("Log4j", ["log4j"]),

    # ==========================================================
    # Python Ecosystem
    # ==========================================================

    Technology("Django", ["django"]),
    Technology("Flask", ["flask"]),
    Technology("FastAPI", ["fastapi"]),
    Technology("Pandas", ["pandas"]),
    Technology("NumPy", ["numpy"]),
    Technology("SciPy", ["scipy"]),
    Technology("Matplotlib", ["matplotlib"]),
    Technology("Scikit-learn", ["scikit-learn", "sklearn"]),
    Technology("TensorFlow", ["tensorflow"]),
    Technology("PyTorch", ["pytorch"]),
    Technology("OpenCV", ["opencv"]),
    Technology("Jupyter", ["jupyter"]),
    Technology("Celery", ["celery"]),

    # ==========================================================
    # .NET
    # ==========================================================

    Technology(".NET", [".net", "dotnet"]),
    Technology(".NET Core", [".net core", "dotnet core"]),
    Technology("ASP.NET", ["asp.net"]),
    Technology("ASP.NET Core", ["asp.net core"]),
    Technology("Entity Framework", ["entity framework"]),
    Technology("LINQ", ["linq"]),

    # ==========================================================
    # Frontend
    # ==========================================================

    Technology("HTML", ["html"]),
    Technology("CSS", ["css"]),
    Technology("Bootstrap", ["bootstrap"]),
    Technology("React", ["react", "reactjs", "react.js"]),
    Technology("Redux", ["redux"]),
    Technology("Angular", ["angular"]),
    Technology("Vue.js", ["vue", "vue.js"]),
    Technology("Next.js", ["next", "next.js"]),
    Technology("Nuxt.js", ["nuxt", "nuxt.js"]),
    Technology("Node.js", ["node", "nodejs", "node.js"]),
    Technology("Express.js", ["express", "express.js"]),
    Technology("Tailwind CSS", ["tailwind", "tailwind css"]),
    Technology("Material UI", ["material ui", "mui"]),
    Technology("jQuery", ["jquery"]),

    # ==========================================================
    # APIs
    # ==========================================================

    Technology("REST", ["rest", "rest api", "restful"]),
    Technology("GraphQL", ["graphql"]),
    Technology("SOAP", ["soap"]),
    Technology("gRPC", ["grpc"]),

    # ==========================================================
    # Databases
    # ==========================================================

    Technology("SQL", ["sql"]),
    Technology("MySQL", ["mysql"]),
    Technology("PostgreSQL", ["postgres", "postgresql"]),
    Technology("SQL Server", ["sql server", "mssql"]),
    Technology("Oracle", ["oracle"]),
    Technology("SQLite", ["sqlite"]),
    Technology("MongoDB", ["mongodb"]),
    Technology("Redis", ["redis"]),
    Technology("Cassandra", ["cassandra"]),
    Technology("DynamoDB", ["dynamodb"]),
    Technology("Elasticsearch", ["elasticsearch"]),
    Technology("Neo4j", ["neo4j"]),
        # ==========================================================
    # Cloud
    # ==========================================================

    Technology("AWS", ["aws", "amazon web services"]),
    Technology("Azure", ["azure"]),
    Technology("GCP", ["gcp", "google cloud", "google cloud platform"]),
    Technology("Lambda", ["lambda", "aws lambda"]),
    Technology("EC2", ["ec2"]),
    Technology("S3", ["s3"]),
    Technology("CloudFormation", ["cloudformation"]),
    Technology("Terraform", ["terraform"]),
    Technology("OpenStack", ["openstack"]),

    # ==========================================================
    # Containers & Orchestration
    # ==========================================================

    Technology("Docker", ["docker"]),
    Technology("Docker Compose", ["docker compose"]),
    Technology("Kubernetes", ["kubernetes", "k8s"]),
    Technology("Helm", ["helm"]),
    Technology("OpenShift", ["openshift"]),

    # ==========================================================
    # CI / CD
    # ==========================================================

    Technology("Jenkins", ["jenkins"]),
    Technology("GitHub Actions", ["github actions"]),
    Technology("GitLab CI", ["gitlab ci"]),
    Technology("Azure DevOps", ["azure devops"]),
    Technology("TeamCity", ["teamcity"]),

    # ==========================================================
    # Version Control
    # ==========================================================

    Technology("Git", ["git"]),
    Technology("GitHub", ["github"]),
    Technology("GitLab", ["gitlab"]),
    Technology("Bitbucket", ["bitbucket"]),

    # ==========================================================
    # Messaging
    # ==========================================================

    Technology("Kafka", ["kafka"]),
    Technology("RabbitMQ", ["rabbitmq"]),
    Technology("ActiveMQ", ["activemq"]),
    Technology("IBM MQ", ["ibm mq"]),
    Technology("Redis Streams", ["redis streams"]),

    # ==========================================================
    # Microservices
    # ==========================================================

    Technology("Microservices", ["microservice", "microservices"]),
    Technology("Service Discovery", ["service discovery"]),
    Technology("Eureka", ["eureka"]),
    Technology("Feign", ["feign"]),
    Technology("API Gateway", ["api gateway"]),

    # ==========================================================
    # AI / GenAI / RAG
    # ==========================================================

    Technology("Machine Learning", ["machine learning", "ml"]),
    Technology("Deep Learning", ["deep learning"]),
    Technology("Generative AI", ["generative ai", "genai"]),
    Technology("LLM", ["llm", "large language model"]),
    Technology("OpenAI", ["openai", "chatgpt", "gpt"]),
    Technology("LangChain", ["langchain"]),
    Technology("LangGraph", ["langgraph"]),
    Technology("LlamaIndex", ["llamaindex"]),
    Technology("RAG", ["rag", "retrieval augmented generation"]),
    Technology("Embeddings", ["embedding", "embeddings"]),
    Technology("Vector Database", ["vector database", "vector db"]),
    Technology("FAISS", ["faiss"]),
    Technology("ChromaDB", ["chromadb", "chroma"]),
    Technology("Pinecone", ["pinecone"]),
    Technology("Prompt Engineering", ["prompt engineering"]),

    # ==========================================================
    # Big Data
    # ==========================================================

    Technology("Spark", ["spark", "apache spark"]),
    Technology("Hadoop", ["hadoop"]),
    Technology("Hive", ["hive"]),
    Technology("Airflow", ["airflow"]),
    Technology("Databricks", ["databricks"]),

    # ==========================================================
    # Testing
    # ==========================================================

    Technology("JUnit", ["junit"]),
    Technology("Mockito", ["mockito"]),
    Technology("PyTest", ["pytest"]),
    Technology("Selenium", ["selenium"]),
    Technology("Cypress", ["cypress"]),
    Technology("Postman", ["postman"]),
    Technology("JUnit5", ["junit5"]),
    Technology("TestNG", ["testng"]),

    # ==========================================================
    # Monitoring
    # ==========================================================

    Technology("Prometheus", ["prometheus"]),
    Technology("Grafana", ["grafana"]),
    Technology("ELK", ["elk"]),
    Technology("Kibana", ["kibana"]),
    Technology("Splunk", ["splunk"]),

    # ==========================================================
    # Security
    # ==========================================================

    Technology("JWT", ["jwt"]),
    Technology("OAuth2", ["oauth2", "oauth"]),
    Technology("Spring Security", ["spring security"]),
    Technology("Keycloak", ["keycloak"]),

    # ==========================================================
    # Build Tools
    # ==========================================================

    Technology("Gradle", ["gradle"]),
    Technology("Maven", ["maven"]),
    Technology("NPM", ["npm"]),
    Technology("Yarn", ["yarn"]),

    # ==========================================================
    # Operating Systems
    # ==========================================================

    Technology("Linux", ["linux"]),
    Technology("Windows", ["windows"]),
    Technology("Unix", ["unix"]),

]