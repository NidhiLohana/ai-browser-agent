interface MessageProps {
  role: "user" | "assistant";
  text: string;
}

const Message = ({ role, text }: MessageProps) => {
  return (
    <div className={`message-row ${role}`}>
      <div className="message">

        <div className="message-header">
          {role === "user" ? "You" : "Assistant"}
        </div>

        <div className="message-content">
          {text}
        </div>

      </div>
    </div>
  );
};

export default Message;