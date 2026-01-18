'use client';

import React, { useState, useEffect, useRef } from 'react';
import {
  workflowsAPI,
  nodesAPI,
  edgesAPI,
  chatbotAPI,
  Workflow,
  Node,
  Edge,
  WorkflowDetail,
} from '@/lib/api';
import { Plus, Edit2, Trash2, Send, X } from 'lucide-react';

type View = 'builder' | 'tester';

interface EditingNode {
  id: string;
  type: 'question' | 'answer';
  content: string;
}

interface LinkingState {
  questionNodeId: string | null;
  isLinking: boolean;
}

export default function ChatbotBuilder() {
  const [view, setView] = useState<View>('builder');
  const [workflows, setWorkflows] = useState<Workflow[]>([]);
  const [selectedWorkflow, setSelectedWorkflow] = useState<WorkflowDetail | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  // Builder state
  const [editingNode, setEditingNode] = useState<EditingNode | null>(null);
  const [linkingState, setLinkingState] = useState<LinkingState>({ questionNodeId: null, isLinking: false });

  // Tester state
  const [messages, setMessages] = useState<Array<{ role: 'user' | 'bot'; content: string }>>([]);
  const [inputValue, setInputValue] = useState('');
  const [chatLoading, setChatLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  // Load workflows on mount
  useEffect(() => {
    const init = async () => {
      try {
        await loadWorkflows();
      } catch (err) {
        console.error('Initial load failed:', err);
      }
    };
    init();
  }, []);

  // Auto-scroll to bottom in tester
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  const loadWorkflows = async () => {
    try {
      setLoading(true);
      const data = await workflowsAPI.list();
      setWorkflows(data);
      if (data.length > 0) {
        loadWorkflowDetail(data[0].id);
      }
      setError(null);
    } catch (err: any) {
      const message = err?.response?.data?.detail || err?.message || 'Failed to load workflows';
      setError(message);
      console.error('Load workflows error:', err);
    } finally {
      setLoading(false);
    }
  };

  const loadWorkflowDetail = async (workflowId: string) => {
    try {
      setLoading(true);
      const data = await workflowsAPI.get(workflowId);
      setSelectedWorkflow(data);
      setError(null);
    } catch (err: any) {
      const message = err?.response?.data?.detail || err?.message || 'Failed to load workflow';
      setError(message);
      console.error('Load workflow detail error:', err);
    } finally {
      setLoading(false);
    }
  };

  const createNewWorkflow = async () => {
    const name = prompt('Enter workflow name:');
    if (!name) return;

    try {
      setLoading(true);
      const workflow = await workflowsAPI.create({ name });
      setWorkflows([workflow, ...workflows]);
      loadWorkflowDetail(workflow.id);
      setError(null);
    } catch (err: any) {
      const message = err?.response?.data?.detail || err?.message || 'Failed to create workflow';
      setError(message);
      console.error('Create workflow error:', err);
    } finally {
      setLoading(false);
    }
  };

  const addNode = async (type: 'question' | 'answer') => {
    if (!selectedWorkflow) return;

    const content = prompt(`Enter ${type} text:`);
    if (!content) return;

    try {
      setLoading(true);
      await nodesAPI.create({
        workflow_id: selectedWorkflow.id,
        type,
        content,
        ui_x: type === 'question' ? 100 : 500,
        ui_y: 100,
      });
      // Reload workflow to get updated nodes
      loadWorkflowDetail(selectedWorkflow.id);
      setError(null);
    } catch (err) {
      let errorMsg = 'Failed to create node';
      if (err instanceof Error) {
        // Check if it's a duplicate error from backend
        if (err.message.includes('already exists')) {
          errorMsg = 'This ' + type + ' already exists in this workflow!';
        } else {
          errorMsg = err.message;
        }
      }
      setError(errorMsg);
    } finally {
      setLoading(false);
    }
  };

  const updateNode = async (nodeId: string, content: string) => {
    if (!selectedWorkflow) return;

    try {
      setLoading(true);
      await nodesAPI.update(nodeId, { content });
      loadWorkflowDetail(selectedWorkflow.id);
      setEditingNode(null);
      setError(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update node');
    } finally {
      setLoading(false);
    }
  };

  const deleteNode = async (nodeId: string) => {
    if (!selectedWorkflow || !confirm('Delete this node?')) return;

    try {
      setLoading(true);
      await nodesAPI.delete(nodeId);
      loadWorkflowDetail(selectedWorkflow.id);
      setError(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to delete node');
    } finally {
      setLoading(false);
    }
  };

  const startLinking = (questionNodeId: string) => {
    setLinkingState({ questionNodeId, isLinking: true });
  };

  const completeLink = async (answerNodeId: string) => {
    if (!selectedWorkflow || !linkingState.questionNodeId) return;

    try {
      setLoading(true);
      await edgesAPI.create({
        workflow_id: selectedWorkflow.id,
        question_node_id: linkingState.questionNodeId,
        answer_node_id: answerNodeId,
      });
      setLinkingState({ questionNodeId: null, isLinking: false });
      loadWorkflowDetail(selectedWorkflow.id);
      setError(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create link');
    } finally {
      setLoading(false);
    }
  };

  const disconnectEdge = async (edgeId: string) => {
    if (!selectedWorkflow) return;

    try {
      setLoading(true);
      await edgesAPI.delete(edgeId);
      loadWorkflowDetail(selectedWorkflow.id);
      setError(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to delete link');
    } finally {
      setLoading(false);
    }
  };

  const sendMessage = async () => {
    if (!inputValue.trim() || !selectedWorkflow) return;

    const userMessage = inputValue;
    setInputValue('');
    setMessages([...messages, { role: 'user', content: userMessage }]);
    setChatLoading(true);

    try {
      const response = await chatbotAPI.ask(selectedWorkflow.id, userMessage);
      setMessages((prev) => [...prev, { role: 'bot', content: response.answer }]);
    } catch (err) {
      const errorMsg = err instanceof Error ? err.message : 'Failed to get response';
      setMessages((prev) => [...prev, { role: 'bot', content: `Error: ${errorMsg}` }]);
    } finally {
      setChatLoading(false);
    }
  };

  const getConnectedAnswer = (questionNodeId: string): Node | undefined => {
    if (!selectedWorkflow) return;
    const edge = selectedWorkflow.edges.find((e) => e.question_node_id === questionNodeId);
    if (!edge) return;
    return selectedWorkflow.nodes.find((n) => n.id === edge.answer_node_id);
  };

  const getConnectedQuestion = (answerNodeId: string): Node | undefined => {
    if (!selectedWorkflow) return;
    const edge = selectedWorkflow.edges.find((e) => e.answer_node_id === answerNodeId);
    if (!edge) return;
    return selectedWorkflow.nodes.find((n) => n.id === edge.question_node_id);
  };

  if (loading && !selectedWorkflow) {
    return (
      <div className="flex items-center justify-center min-h-screen bg-gradient-to-br from-purple-600 via-pink-600 to-blue-600">
        <div className="text-white text-2xl">Loading...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-gradient-to-r from-purple-600 via-pink-600 to-blue-600 text-white shadow-lg">
        <div className="max-w-7xl mx-auto px-4 py-6">
          <div className="flex items-center justify-between mb-4">
            <h1 className="text-4xl font-bold">Chatbot Builder</h1>
            <button
              onClick={createNewWorkflow}
              className="bg-white text-purple-600 px-4 py-2 rounded-lg font-semibold hover:bg-gray-100 transition"
            >
              + New Workflow
            </button>
          </div>

          {/* Workflow Selector */}
          <div className="flex gap-2 overflow-x-auto pb-2">
            {workflows.map((workflow) => (
              <button
                key={workflow.id}
                onClick={() => loadWorkflowDetail(workflow.id)}
                className={`px-4 py-2 rounded-lg font-semibold transition whitespace-nowrap ${
                  selectedWorkflow?.id === workflow.id
                    ? 'bg-white text-purple-600'
                    : 'bg-purple-700 hover:bg-purple-800 text-white'
                }`}
              >
                {workflow.name}
              </button>
            ))}
          </div>

          {/* View Tabs */}
          <div className="flex gap-4 mt-4">
            <button
              onClick={() => setView('builder')}
              className={`px-4 py-2 rounded-lg font-semibold transition ${
                view === 'builder'
                  ? 'bg-white text-purple-600'
                  : 'bg-purple-700 hover:bg-purple-800 text-white'
              }`}
            >
              Builder
            </button>
            <button
              onClick={() => setView('tester')}
              className={`px-4 py-2 rounded-lg font-semibold transition ${
                view === 'tester'
                  ? 'bg-white text-purple-600'
                  : 'bg-purple-700 hover:bg-purple-800 text-white'
              }`}
            >
              Tester
            </button>
          </div>
        </div>
      </header>

      {/* Error Message */}
      {error && (
        <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 m-4 rounded">
          {error}
          <button onClick={() => setError(null)} className="ml-2 font-bold">
            ×
          </button>
        </div>
      )}

      {/* Main Content */}
      {selectedWorkflow && (
        <div className="max-w-7xl mx-auto px-4 py-8">
          {view === 'builder' ? (
            // Builder View
            <div>
              <div className="flex gap-4 mb-8">
                <button
                  onClick={() => addNode('question')}
                  disabled={loading}
                  className="flex items-center gap-2 bg-gradient-blue text-white px-6 py-3 rounded-lg font-semibold hover:shadow-lg transition disabled:opacity-50"
                >
                  <Plus size={20} /> Add Question
                </button>
                <button
                  onClick={() => addNode('answer')}
                  disabled={loading}
                  className="flex items-center gap-2 bg-gradient-green text-white px-6 py-3 rounded-lg font-semibold hover:shadow-lg transition disabled:opacity-50"
                >
                  <Plus size={20} /> Add Answer
                </button>
              </div>

              {linkingState.isLinking && (
                <div className="bg-yellow-100 border-l-4 border-yellow-500 text-yellow-700 p-4 mb-8">
                  Click an Answer to complete the connection
                </div>
              )}

              <div className="grid grid-cols-2 gap-8">
                {/* Questions Column */}
                <div>
                  <h2 className="text-2xl font-bold text-gray-800 mb-4">Questions</h2>
                  <div className="space-y-4">
                    {selectedWorkflow.nodes
                      .filter((n) => n.type === 'question')
                      .map((node) => {
                        const connectedAnswer = getConnectedAnswer(node.id);
                        const isLinkingThis = linkingState.questionNodeId === node.id;

                        return (
                          <div
                            key={node.id}
                            className={`p-4 rounded-lg shadow-md transition ${
                              isLinkingThis
                                ? 'border-4 border-yellow-400 bg-blue-50'
                                : 'bg-gradient-to-br from-blue-400 to-blue-600 text-white'
                            }`}
                          >
                            <div className="flex items-start justify-between mb-2">
                              <span className="bg-blue-700 text-white px-2 py-1 rounded text-xs font-bold">
                                QUESTION
                              </span>
                              <div className="flex gap-2">
                                <button
                                  onClick={() => setEditingNode({ id: node.id, type: 'question', content: node.content })}
                                  className="hover:scale-110 transition"
                                >
                                  <Edit2 size={18} />
                                </button>
                                <button onClick={() => deleteNode(node.id)} className="hover:scale-110 transition">
                                  <Trash2 size={18} />
                                </button>
                              </div>
                            </div>

                            <p className="text-sm mb-4 break-words">{node.content}</p>

                            {connectedAnswer ? (
                              <div className="bg-green-600 text-white px-3 py-2 rounded text-sm font-semibold mb-2">
                                ✓ Connected
                              </div>
                            ) : (
                              <button
                                onClick={() => startLinking(node.id)}
                                disabled={linkingState.isLinking}
                                className="w-full bg-white text-blue-600 px-3 py-2 rounded text-sm font-semibold hover:bg-gray-100 transition disabled:opacity-50"
                              >
                                Link to Answer
                              </button>
                            )}
                          </div>
                        );
                      })}
                  </div>
                </div>

                {/* Answers Column */}
                <div>
                  <h2 className="text-2xl font-bold text-gray-800 mb-4">Answers</h2>
                  <div className="space-y-4">
                    {selectedWorkflow.nodes
                      .filter((n) => n.type === 'answer')
                      .map((node) => {
                        const connectedQuestion = getConnectedQuestion(node.id);
                        const isLinkTarget = linkingState.questionNodeId !== node.id;

                        return (
                          <div
                            key={node.id}
                            onClick={() =>
                              linkingState.isLinking && isLinkTarget && completeLink(node.id)
                            }
                            className={`p-4 rounded-lg shadow-md transition cursor-pointer ${
                              linkingState.isLinking && isLinkTarget
                                ? 'border-4 border-yellow-400 bg-green-50 hover:bg-green-100'
                                : 'bg-gradient-to-br from-green-400 to-green-600 text-white'
                            }`}
                          >
                            <div className="flex items-start justify-between mb-2">
                              <span className="bg-green-700 text-white px-2 py-1 rounded text-xs font-bold">
                                ANSWER
                              </span>
                              <div className="flex gap-2">
                                <button
                                  onClick={(e) => {
                                    e.stopPropagation();
                                    setEditingNode({
                                      id: node.id,
                                      type: 'answer',
                                      content: node.content,
                                    });
                                  }}
                                  className="hover:scale-110 transition"
                                >
                                  <Edit2 size={18} />
                                </button>
                                <button
                                  onClick={(e) => {
                                    e.stopPropagation();
                                    deleteNode(node.id);
                                  }}
                                  className="hover:scale-110 transition"
                                >
                                  <Trash2 size={18} />
                                </button>
                              </div>
                            </div>

                            <p className="text-sm mb-4 break-words">{node.content}</p>

                            {connectedQuestion ? (
                              <div className="flex items-center justify-between">
                                <span className="text-sm bg-white bg-opacity-20 px-2 py-1 rounded">
                                  Connected to: {connectedQuestion.content.substring(0, 30)}...
                                </span>
                                <button
                                  onClick={(e) => {
                                    e.stopPropagation();
                                    const edge = selectedWorkflow.edges.find(
                                      (ed) => ed.answer_node_id === node.id
                                    );
                                    if (edge) disconnectEdge(edge.id);
                                  }}
                                  className="text-white hover:text-red-200 transition text-xs font-semibold"
                                >
                                  Disconnect
                                </button>
                              </div>
                            ) : (
                              <span className="text-sm text-white opacity-70">Not connected</span>
                            )}
                          </div>
                        );
                      })}
                  </div>
                </div>
              </div>
            </div>
          ) : (
            // Tester View
            <div className="flex flex-col h-[600px] bg-white rounded-lg shadow-lg overflow-hidden">
              {/* Chat Messages */}
              <div className="flex-1 overflow-y-auto p-6 bg-gray-50 space-y-4">
                {messages.length === 0 && (
                  <div className="flex items-center justify-center h-full">
                    <p className="text-gray-400 text-center">
                      Start chatting with your bot. Type a question to get started.
                    </p>
                  </div>
                )}

                {messages.map((msg, idx) => (
                  <div key={idx} className={`flex gap-3 ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
                    {msg.role === 'bot' && (
                      <div className="w-8 h-8 rounded-full bg-gradient-blue text-white flex items-center justify-center flex-shrink-0">
                        🤖
                      </div>
                    )}

                    <div
                      className={`max-w-xs lg:max-w-md px-4 py-2 rounded-lg ${
                        msg.role === 'user'
                          ? 'bg-gradient-blue text-white rounded-br-none'
                          : 'bg-gray-200 text-gray-800 rounded-bl-none'
                      }`}
                    >
                      <p className="text-sm break-words">{msg.content}</p>
                    </div>

                    {msg.role === 'user' && (
                      <div className="w-8 h-8 rounded-full bg-gradient-purple text-white flex items-center justify-center flex-shrink-0">
                        👤
                      </div>
                    )}
                  </div>
                ))}

                {chatLoading && (
                  <div className="flex gap-3 justify-start">
                    <div className="w-8 h-8 rounded-full bg-gradient-blue text-white flex items-center justify-center flex-shrink-0">
                      🤖
                    </div>
                    <div className="bg-gray-200 text-gray-800 px-4 py-2 rounded-lg">
                      <p className="text-sm">Thinking...</p>
                    </div>
                  </div>
                )}

                <div ref={messagesEndRef} />
              </div>

              {/* Chat Input */}
              <div className="bg-white border-t p-4">
                <div className="flex gap-3">
                  <input
                    type="text"
                    value={inputValue}
                    onChange={(e) => setInputValue(e.target.value)}
                    onKeyPress={(e) => e.key === 'Enter' && sendMessage()}
                    placeholder="Type your question..."
                    className="flex-1 px-4 py-2 border border-gray-300 rounded-full focus:outline-none focus:border-purple-500"
                    disabled={chatLoading}
                  />
                  <button
                    onClick={sendMessage}
                    disabled={!inputValue.trim() || chatLoading}
                    className="bg-gradient-purple text-white px-6 py-2 rounded-full hover:shadow-lg transition disabled:opacity-50 flex items-center gap-2"
                  >
                    <Send size={18} /> Send
                  </button>
                </div>
              </div>
            </div>
          )}
        </div>
      )}

      {/* Edit Node Modal */}
      {editingNode && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
          <div className="bg-white rounded-lg shadow-xl max-w-md w-full p-6">
            <div className="flex items-center justify-between mb-4">
              <h3 className="text-xl font-bold">Edit {editingNode.type}</h3>
              <button onClick={() => setEditingNode(null)} className="text-gray-400 hover:text-gray-600">
                <X size={24} />
              </button>
            </div>

            <textarea
              value={editingNode.content}
              onChange={(e) =>
                setEditingNode({
                  ...editingNode,
                  content: e.target.value,
                })
              }
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:border-purple-500 mb-4"
              rows={4}
            />

            <div className="flex gap-3">
              <button
                onClick={() =>
                  updateNode(editingNode.id, editingNode.content)
                }
                className="flex-1 bg-gradient-purple text-white py-2 rounded-lg font-semibold hover:shadow-lg transition"
              >
                Save
              </button>
              <button
                onClick={() => setEditingNode(null)}
                className="flex-1 bg-gray-300 text-gray-800 py-2 rounded-lg font-semibold hover:bg-gray-400 transition"
              >
                Cancel
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
