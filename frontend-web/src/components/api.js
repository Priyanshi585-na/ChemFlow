export const authFetch = async (url, options = {}) => {
  const token = localStorage.getItem("access");

  const response = await fetch(url, {
    ...options,
    headers: {
      ...options.headers,
      Authorization: `Bearer ${token}`,
    },
  });

  if (response.status === 401) {
    localStorage.removeItem("access");
    window.location.href = "/login";
    return;
  }

  return response;
};
