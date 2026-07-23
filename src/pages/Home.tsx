import { useEffect, useState } from "react";
import axios from "axios";

import Sidebar from "../components/Sidebar/Sidebar";
import ChatWindow from "../components/Chat/ChatWindow";

interface Chat {
    id: string;
    title: string;
}

interface Message {
    id: string;
    role: "user" | "assistant";
    content: string;
}

const Home = () => {

    //------------------------------------------
    // Sidebar Chats
    //------------------------------------------

    const [chats, setChats] = useState<Chat[]>([]);

    //------------------------------------------
    // Selected Chat
    //------------------------------------------

    const [selectedChat, setSelectedChat] = useState<string>("");

    //------------------------------------------
    // Messages of selected chat
    //------------------------------------------

    const [messages, setMessages] = useState<Message[]>([]);

    //------------------------------------------
    // Typing Indicator
    //------------------------------------------

    const [loading, setLoading] = useState(false);

    //------------------------------------------
    // Load chats when app starts
    //------------------------------------------

    useEffect(() => {
        getChats();
    }, []);

    //------------------------------------------
    // Whenever selected chat changes,
    // load its messages
    //------------------------------------------

    useEffect(() => {

        if (selectedChat) {
            getMessages(selectedChat);
        }

    }, [selectedChat]);

    //------------------------------------------
    // GET /chats
    //------------------------------------------

    const getChats = async () => {

        try {

            const response = await axios.get(
                "http://localhost:8000/chats"
            );

            setChats(response.data);

            if (response.data.length > 0 && selectedChat === "") {
                setSelectedChat(response.data[0].id);
            }

        }
        catch (err) {
            console.log(err);
        }

    };

    //------------------------------------------
    // POST /chat/new
    //------------------------------------------

    const newChat = async () => {

        try {

            const response = await axios.post(
                "http://localhost:8000/chat/new"
            );

            const chatId = response.data.chat_id;

            await getChats();

            setSelectedChat(chatId);

        }
        catch (err) {
            console.log(err);
        }

    };

    //------------------------------------------
    // Select chat from sidebar
    //------------------------------------------

    const selectChat = (chatId: string) => {

        setSelectedChat(chatId);

    };

    //------------------------------------------
    // GET /chat/{chat_id}
    //------------------------------------------

    const getMessages = async (chatId: string) => {

        try {

            const response = await axios.get(
                `http://localhost:8000/chat/${chatId}`
            );

            setMessages(response.data);

        }
        catch (err) {
            console.log(err);
        }

    };

    //------------------------------------------
    // POST /chat/{chat_id}
    //------------------------------------------

    const sendMessage = async (text: string) => {

        if (!selectedChat) return;

        // Show user message immediately
        const userMessage: Message = {
            id: Date.now().toString(),
            role: "user",
            content: text,
        };

        setMessages(prev => [...prev, userMessage]);

        setLoading(true);

        try {

            const response = await axios.post(

                `http://localhost:8000/chat/${selectedChat}`,

                {
                    message: text,
                }

            );

            // If backend returns only assistant message
            setMessages(response.data);
            // If your backend instead returns the
            // complete updated chat, replace above with:
            // setMessages(response.data);

        }
        catch (err) {
            console.log(err);
        }
        finally {
            setLoading(false);
        }

    };

    return (

        <div className="app">

            <Sidebar

                chats={chats}

                selectedChat={selectedChat}

                onSelectChat={selectChat}

                onNewChat={newChat}

            />

            <ChatWindow

                messages={messages}

                loading={loading}

                onSend={sendMessage}

            />

        </div>

    );

};

export default Home;