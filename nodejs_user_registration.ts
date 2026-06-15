import express, { Request, Response, NextFunction } from "express";

const app = express();

app.use(express.json());

interface User {
  id: number;
  name: string;
  email: string;
}

interface RegisterRequestBody {
  name: string;
  email: string;
  password: string;
}

const users: User[] = [
  {
    id: 1,
    name: "Existing User",
    email: "existing@example.com",
  },
];

function isValidEmail(email: string): boolean {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return emailRegex.test(email);
}

app.post(
  "/api/users/register",
  (
    req: Request<{}, {}, RegisterRequestBody>,
    res: Response,
    next: NextFunction
  ): void => {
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

      const existingUser = users.find(
        (user) => user.email.toLowerCase() === email.toLowerCase()
      );

      if (existingUser) {
        res.status(409).json({
          success: false,
          message: "Email already exists.",
        });
        return;
      }

      const newUser: User = {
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
    } catch (error) {
      next(error);
    }
  }
);

app.use((err: Error, req: Request, res: Response, next: NextFunction): void => {
  console.error(err);

  res.status(500).json({
    success: false,
    message: "Internal Server Error",
  });
});

const PORT: number = Number(process.env.PORT) || 3000;

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
