import { createBrowserRouter } from "react-router-dom";
import ProtectedRoute from "../auth/ProtectedRoute.jsx";
import AppLayout from "../layouts/AppLayout.jsx";
import DashboardPage from "../pages/DashboardPage.jsx";
import HomePage from "../pages/CareerHomePage.jsx";
import JobMarketPage from "../pages/JobMarketPage.jsx";
import LoginPage from "../pages/LoginPage.jsx";
import MatchingPage from "../pages/MatchingPage.jsx";
import RegisterPage from "../pages/RegisterPage.jsx";
import ResumeUploadPage from "../pages/ResumeUploadPage.jsx";
import PredictionPage from "../pages/PredictionPage.jsx";
import RecommendationsPage from "../pages/RecommendationsPage.jsx";

export const router = createBrowserRouter([
  {
    element: <AppLayout />,
    children: [
      {
        path: "/",
        element: <HomePage />,
      },
      {
        path: "/login",
        element: <LoginPage />,
      },
      {
        path: "/register",
        element: <RegisterPage />,
      },
      {
        element: <ProtectedRoute />,
        children: [
          {
            path: "/dashboard",
            element: <DashboardPage />,
          },
          {
            path: "/resumes",
            element: <ResumeUploadPage />,
          },
          {
            path: "/jobs",
            element: <JobMarketPage />,
          },
          {
            path: "/matching",
            element: <MatchingPage />,
          },
          {
            path: "/prediction",
            element: <PredictionPage />,
          },
          {
            path: "/recommendations",
            element: <RecommendationsPage />,
          },
        ],
      },
    ],
  },
]);
