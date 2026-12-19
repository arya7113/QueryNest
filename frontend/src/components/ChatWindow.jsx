import { useContext, useEffect, useRef } from "react";
import { ChatContext } from "../chat/ChatContext";
import ReactMarkdown from "react-markdown";
import remarkMath from "remark-math";
import rehypeKatex from "rehype-katex";
import "katex/dist/katex.min.css";

export default function ChatWindow() {
    const { currentChatId, messages, loadingMessages, thinking } = useContext(ChatContext);
    const bottomRef = useRef(null);

    useEffect(() => {
      bottomRef.current?.scrollIntoView({ behavior: "smooth" });
    }, [messages, thinking]);

    if (!currentChatId && messages.length === 0 && !thinking) {
        return (
            <div className="flex flex-1 flex-col items-center justify-center text-center px-4">
                <h2 className="text-2xl font-semibold">What's on your mind?</h2>
                <p className="mt-2 text-sm text-gray-500">Type a message below to start a new chat.</p>
            </div>
        );
    }

    if (loadingMessages) {
        return (
            <div className="flex flex-1 items-center justify-center text-sm text-gray-500">
                Loading messages...
            </div>
        );
    }

    return (
    <div className="flex-1 overflow-y-auto">
      <div className="max-w-3xl mx-auto px-4 py-6 space-y-4">
        {messages.map((msg) => (
          <div
            key={msg.id}
            className={`flex ${msg.role === "user" ? "justify-end" : "justify-start"}`}
          >          
            <div
              className={`max-w-[80%] px-4 py-2 rounded-2xl wrap-break-word ${
                msg.role === "user" ? "bg-gray-100 whitespace-pre-wrap" : "bg-gray-700 text-white"
              }`}
            >
              {msg.role === "assistant" ? (
                <div className="[&_p]:my-2 [&_ul]:list-disc [&_ul]:pl-5 [&_ol]:list-decimal [&_ol]:pl-5 [&_li]:my-1 [&_strong]:font-semibold [&_h1]:text-lg [&_h2]:text-base [&_h3]:font-semibold">
                  <ReactMarkdown remarkPlugins={[remarkMath]} rehypePlugins={[rehypeKatex]}>
                    {msg.content}
                  </ReactMarkdown>
                </div>
              ) : (
                msg.content
              )}
              {msg.sources?.length > 0 && (
                <div className="mt-3 pt-2 border-t border-gray-500 text-xs space-y-1">
                  <div className="font-semibold text-gray-300">Sources</div>
                  {msg.sources.map((s) => (
                    <a
                      key={s.rank}
                      href={`https://arxiv.org/abs/${s.arxiv_id}`}
                      target="_blank"
                      rel="noreferrer"
                      className="block text-gray-300 hover:text-white hover:underline"
                    >
                      [{s.rank}] {s.title} — {s.section}
                    </a>
                  ))}
                </div>
              )}
            </div>
          </div>
        ))}
        {thinking && <div className="text-sm text-gray-400">Thinking...</div>}
        <div ref={bottomRef} />
      </div>
    </div>
  );
};
