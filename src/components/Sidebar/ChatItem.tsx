    interface ChatItemProps {
  title: string;
  active?: boolean;
  onClick?: () => void;
}

const ChatItem = ({
  title,
  active = false,
  onClick,
}: ChatItemProps) => {
  return (
    <button
      className={`chat-item ${active ? "active" : ""}`}
      onClick={onClick}
    >
      <span className="chat-title">{title}</span>
    </button>
  );
};

export default ChatItem;