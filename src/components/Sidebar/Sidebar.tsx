import "./Sidebar.css";
import ChatItem from "./ChatItem";

interface Chat {
  id: string;
  title: string;
}

interface SidebarProps {
  chats?: Chat[];
  selectedChat?: string;
  onSelectChat?: (id: string) => void;
  onNewChat?: () => void;
}

const Sidebar = ({
  chats = [
    { id: "1", title: "Python Agent" },
    { id: "2", title: "Resume Review" },
    { id: "3", title: "Rocket Team" },
  ],
  selectedChat = "1",
  onSelectChat = () => {},
  onNewChat = () => {},
}: SidebarProps) => {
  return (
    <aside className="sidebar">
      <button className="new-chat-btn" onClick={onNewChat}>
        + New Chat
      </button>

      <div className="chat-list">
        {chats.map((chat) => (
          <ChatItem
            key={chat.id}
            title={chat.title}
            active={selectedChat === chat.id}
            onClick={() => onSelectChat(chat.id)}
          />
        ))}
      </div>

      <div className="sidebar-footer">
        <div className="profile">
          <div className="avatar">N</div>
          <span>Nidhi</span>
        </div>
      </div>
    </aside>
  );
};

export default Sidebar;