const TypingIndicator = () => {
  return (
    <div className="message-row assistant">
      <div className="message">
        <div className="message-header">
          Assistant
        </div>

        <div className="typing">
          <span></span>
          <span></span>
          <span></span>
        </div>
      </div>
    </div>
  );
};

export default TypingIndicator;