import TypingIndicator from "./TypingIndicator";
import ChatInput from "./ChatInput";
import Message from "./Message";
import "./Chat.css";
interface MessageType {
    id: string;
    role: "user" | "assistant";
    content: string;
}

interface ChatWindowProps {

    messages: MessageType[];

    loading: boolean;

    onSend: (message: string) => void;

}

const ChatWindow = ({
    messages,
    loading,
    onSend,
}: ChatWindowProps) => {

    return (

        <main className="chat-window">

            <div className="messages">

                {messages.map(message => (

                    <Message

                        key={message.id}

                        role={message.role}

                        text={message.content}

                    />

                ))}

                {loading && <TypingIndicator />}

            </div>

            <ChatInput

                onSend={onSend}

                disabled={loading}

            />

        </main>

    );

};

export default ChatWindow;