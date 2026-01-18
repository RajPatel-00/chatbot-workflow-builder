# Frontend Setup

## Prerequisites
- Node.js 18+
- npm or yarn

## Installation

1. Copy `.env.local.example` to `.env.local`:
```bash
cp .env.local.example .env.local
```

2. Update the API URL if needed (default: http://localhost:8000)

3. Install dependencies:
```bash
npm install
```

4. Run development server:
```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

## Features

### Builder View
- Create workflows
- Add question and answer nodes
- Link questions to answers (1:1 relationship)
- Edit and delete nodes
- Visual representation with colorful cards

### Tester View
- Chat interface to test the chatbot
- Send questions and get answers
- Real-time message display
- Automatic scrolling

## API Integration

The frontend communicates with the FastAPI backend at:
```
http://localhost:8000/api/v1
```

### Available Endpoints:
- Workflows: CRUD operations
- Nodes: Create, update, delete questions/answers
- Edges: Create/delete links
- Chatbot: Ask questions

## Building for Production

```bash
npm run build
npm run start
```

## Technologies
- Next.js 14
- TypeScript
- Tailwind CSS
- Axios
- Lucide React Icons
