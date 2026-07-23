import { useRef, useState } from "react";

interface ChatInputProps {
  onSend?: (message: string) => void;
  disabled?: boolean;
}

const ChatInput = ({
  onSend = () => {},
  disabled = false,
}: ChatInputProps) => {
  const [message, setMessage] = useState("");
  const textareaRef = useRef<HTMLTextAreaElement>(null);

  const resizeTextarea = () => {
    const textarea = textareaRef.current;

    if (!textarea) return;

    textarea.style.height = "0px";
    textarea.style.height = `${Math.min(textarea.scrollHeight, 180)}px`;
  };

  const handleChange = (e: React.ChangeEvent<HTMLTextAreaElement>) => {
    setMessage(e.target.value);
    resizeTextarea();
  };

  const handleSend = () => {
    if (!message.trim()) return;

    onSend(message);

    setMessage("");

    if (textareaRef.current) {
      textareaRef.current.style.height = "48px";
    }
  };

  const handleKeyDown = (
    e: React.KeyboardEvent<HTMLTextAreaElement>
  ) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div className="chat-input-container">

      <div className="chat-input">

        <textarea
          ref={textareaRef}
          placeholder="Ask anything..."
          value={message}
          onChange={handleChange}
          onKeyDown={handleKeyDown}
          rows={1}
          disabled={disabled}
        />

        <button
          className="send-button"
          onClick={handleSend}
          disabled={!message.trim() || disabled}
        >
          ↑
        </button>

      </div>

      <div className="input-footer">
        AI Browser Assistant may make mistakes. Verify important information.
      </div>

    </div>
  );
};

export default ChatInput;