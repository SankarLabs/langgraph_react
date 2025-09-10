# LangGraph ReAct Agent Implementation

This repository demonstrates two different approaches to implementing a ReAct (Reasoning and Acting) agent for mathematical operations - one using the LangGraph framework and another with a manual implementation.

## 📋 Table of Contents
- [Project Overview](#project-overview)
- [Architecture Comparison](#architecture-comparison)
- [Key Differences](#key-differences)
- [Implementation Examples](#implementation-examples)
- [Setup Instructions](#setup-instructions)
- [Usage](#usage)
- [Framework Advantages](#framework-advantages)

## 🎯 Project Overview

This project showcases the implementation of AI agents that solve mathematical problems using available tools rather than direct computation. Both implementations follow the ReAct pattern where the agent reasons about the problem and acts by calling appropriate tools.

### Tools Available:
- `find_sum(x, y)` - Adds two integers
- `find_product(x, y)` - Multiplies two integers

## 🏗️ Architecture Comparison

### LangGraph Framework Approach
```
┌─────────────────────────────────────────────────────────────┐
│                    LangGraph ReAct Agent                   │
├─────────────────────────────────────────────────────────────┤
│  User Input                                                 │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    ┌──────────────┐    ┌─────────────────┐│
│  │   Agent     │    │    Tools     │    │   Observability ││
│  │   Graph     │◄──►│  Registry    │◄──►│   & Logging     ││
│  │             │    │              │    │                 ││
│  └─────────────┘    └──────────────┘    └─────────────────┘│
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────────────────────────────────────────────────┐│
│  │         Built-in Error Handling & Retry Logic           ││
│  └─────────────────────────────────────────────────────────┘│
│       │                                                     │
│       ▼                                                     │
│  Response with full conversation history                    │
└─────────────────────────────────────────────────────────────┘
```

### Manual Implementation Approach
```
┌─────────────────────────────────────────────────────────────┐
│                 Manual ReAct Implementation                 │
├─────────────────────────────────────────────────────────────┤
│  User Input                                                 │
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────┐    ┌──────────────┐    ┌─────────────────┐│
│  │   Manual    │    │   Manual     │    │   No Built-in   ││
│  │  LLM Call   │◄──►│Tool Registry │    │  Observability  ││
│  │             │    │  (Dict)      │    │                 ││
│  └─────────────┘    └──────────────┘    └─────────────────┘│
│       │                                                     │
│       ▼                                                     │
│  ┌─────────────────────────────────────────────────────────┐│
│  │         Custom JSON Parsing & Error Handling            ││
│  └─────────────────────────────────────────────────────────┘│
│       │                                                     │
│       ▼                                                     │
│  Simple response (no conversation state)                   │
└─────────────────────────────────────────────────────────────┘
```

## 🔄 Execution Flow Diagrams

### LangGraph Flow
```mermaid
graph TD
    A[User Query] --> B[Agent Graph]
    B --> C{Reasoning Step}
    C -->|Need Tool| D[Tool Selection]
    C -->|Direct Answer| H[Final Response]
    D --> E[Tool Execution]
    E --> F[Result Integration]
    F --> G{Continue?}
    G -->|Yes| C
    G -->|No| H
    H --> I[Complete Response with History]
```

### Manual Implementation Flow
```mermaid
graph TD
    A[User Query] --> B[LLM Call]
    B --> C[Parse Response]
    C --> D{JSON Tool Call?}
    D -->|Yes| E[Execute Tool Function]
    D -->|No| F[Return Direct Answer]
    E --> G[Return Tool Result]
    F --> H[End]
    G --> H
```

## 🔍 Key Differences

| Aspect | Manual Implementation | LangGraph Framework |
|--------|----------------------|-------------------|
| **Tool Registry** | Manual dictionary mapping | Automatic `@tool` decorator registration |
| **Parsing** | Custom JSON parsing with try/catch | Built-in message parsing and routing |
| **Error Handling** | Basic try/catch blocks | Comprehensive error recovery and retry logic |
| **Observability** | No built-in logging/tracing | Full conversation tracking and observability |
| **Graph Structure** | Linear execution flow | Dynamic graph-based execution |
| **State Management** | No conversation state | Persistent message history |
| **Extensibility** | Manual code changes required | Easy tool addition with decorators |
| **Multi-step Reasoning** | Single LLM call limitation | Multi-step reasoning with context |
| **Type Safety** | Manual type checking | Automatic type validation from annotations |
| **Testing** | Custom test framework needed | Built-in testing utilities |

## 💻 Implementation Examples

### Manual Implementation (`main_noframework.py`)
```python
# Manual tool registry
tools = {
    "find_sum": find_sum,
    "find_product": find_product
}

# Manual parsing and execution
try:
    action = json.loads(assistant_msg)
    if "tool" in action and action["tool"] in tools:
        func = tools[action["tool"]]
        result = func(**action["args"])
        return f"Answer: {result}"
except json.JSONDecodeError:
    return f"Answer: {assistant_msg}"
```

### LangGraph Implementation (`main_withlanggraph.py`)
```python
# Automatic tool registration
@tool
def find_sum(x:int, y:int) -> int:
    """This function adds two numbers."""
    return x + y

# Simple agent creation
agent_graph = create_react_agent(
    model=model,
    prompt=system_prompt,
    tools=[find_sum, find_product]
)

# Automatic execution and state management
results = agent_graph.invoke(inputs)
```

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8+
- OpenAI API key

### Installation
```bash
# Clone the repository
git clone <repository-url>
cd langgraph_react

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
# Create a .env file with your OpenAI API key:
echo "OPENAI_API_KEY=your_api_key_here" > .env
```

## 🔧 Usage

### Running the LangGraph Implementation
```bash
python main_withlanggraph.py
```

### Running the Manual Implementation
```bash
python main_noframework.py
```

## 🎯 Framework Advantages

### Why Choose LangGraph?

#### 1. **Reduced Boilerplate Code**
- **Manual**: 66 lines of code with custom parsing logic
- **LangGraph**: 47 lines with built-in functionality

#### 2. **Better Error Handling**
```python
# Manual approach - basic error handling
try:
    action = json.loads(assistant_msg)
    # Limited error recovery
except json.JSONDecodeError:
    # Fallback only
```

```python
# LangGraph approach - comprehensive error handling
# Built-in retry logic, validation, and recovery mechanisms
# Automatic handling of malformed responses
```

#### 3. **Enhanced Observability**
- **Manual**: No conversation tracking
- **LangGraph**: Full message history, execution traces, and debugging capabilities

#### 4. **Scalability**
- **Manual**: Adding new tools requires manual registry updates
- **LangGraph**: Simply add `@tool` decorator to any function

#### 5. **Type Safety**
- **Manual**: No automatic type validation
- **LangGraph**: Automatic type checking from function annotations

#### 6. **Multi-step Reasoning**
- **Manual**: Limited to single request-response cycles
- **LangGraph**: Supports complex multi-step reasoning with context preservation

#### 7. **Production Readiness**
- **Manual**: Requires extensive additional development for production use
- **LangGraph**: Built-in features for monitoring, logging, and deployment

## 📊 Performance Comparison

| Metric | Manual Implementation | LangGraph Framework |
|--------|----------------------|-------------------|
| Development Time | High (custom logic required) | Low (framework handles complexity) |
| Maintainability | Low (scattered logic) | High (structured approach) |
| Error Resilience | Basic | Advanced |
| Debugging Capability | Limited | Comprehensive |
| Testing Support | Custom required | Built-in utilities |

## 🔮 Future Enhancements

With LangGraph, you can easily add:
- Memory persistence across sessions
- Multiple agent collaboration
- Advanced tool routing
- Custom node types
- Integration with vector databases
- Streaming responses
- Advanced prompt engineering patterns

## 📝 Dependencies

```
openai==1.12.0
python-dotenv==1.0.0
langgraph==0.0.55
langchain_core==0.1.52
langchain_openai==0.1.1
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Implement your changes
4. Add tests (use built-in LangGraph testing utilities)
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

**Conclusion**: While manual implementations provide complete control, LangGraph offers significant advantages in terms of development speed, maintainability, observability, and production readiness. The framework abstracts away common patterns while providing flexibility for customization, making it the preferred choice for building robust AI agents.