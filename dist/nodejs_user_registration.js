"use strict";
var __importDefault = (this && this.__importDefault) || function (mod) {
    return (mod && mod.__esModule) ? mod : { "default": mod };
};
Object.defineProperty(exports, "__esModule", { value: true });
const express_1 = __importDefault(require("express"));
const app = (0, express_1.default)();
app.use(express_1.default.json());
const users = [
    {
        id: 1,
        name: "Existing User",
        email: "existing@example.com",
    },
];
function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}
app.post("/api/users/register", (req, res, next) => {
    try {
        const { name, email, password } = req.body;
        if (!name || !email || !password) {
            res.status(400).json({
                success: false,
                message: "Name, email, and password are required.",
            });
            return;
        }
        if (!isValidEmail(email)) {
            res.status(400).json({
                success: false,
                message: "Invalid email format.",
            });
            return;
        }
        if (password.length < 6) {
            res.status(400).json({
                success: false,
                message: "Password must be at least 6 characters long.",
            });
            return;
        }
        const existingUser = users.find((user) => user.email.toLowerCase() === email.toLowerCase());
        if (existingUser) {
            res.status(409).json({
                success: false,
                message: "Email already exists.",
            });
            return;
        }
        const newUser = {
            id: users.length + 1,
            name,
            email,
        };
        users.push(newUser);
        res.status(201).json({
            success: true,
            message: "User registered successfully.",
            data: newUser,
        });
    }
    catch (error) {
        next(error);
    }
});
app.use((err, req, res, next) => {
    console.error(err);
    res.status(500).json({
        success: false,
        message: "Internal Server Error",
    });
});
const PORT = Number(process.env.PORT) || 3000;
app.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
});
